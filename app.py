from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from memory_system import MemorySystem
from llm_provider import LLMFactory
import uuid
import base64
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)
CORS(app)

memory = MemorySystem()
llm_factory = LLMFactory()

@app.route('/')
def index():
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    return render_template('index.html', session_id=session['session_id'])

@app.route('/health')
def health():
    env_vars = {
        'DASHSCOPE_API_KEY_SET': bool(os.getenv('DASHSCOPE_API_KEY')),
        'OPENAI_API_KEY_SET': bool(os.getenv('OPENAI_API_KEY')),
        'ANTHROPIC_API_KEY_SET': bool(os.getenv('ANTHROPIC_API_KEY'))
    }
    return jsonify(env_vars)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_input = data.get('message', '')
    session_id = data.get('session_id') or session.get('session_id', str(uuid.uuid4()))
    
    if not user_input:
        return jsonify({'error': 'No message provided'}), 400
    
    memory.add_message(session_id, 'user', user_input)
    
    messages = [{'role': role, 'content': content} 
                for role, content in memory.get_conversation_history(session_id)]
    
    context_parts = memory.build_context_prompt(session_id)
    if context_parts:
        system_prompt = "你是一个智能助手，以下是关于用户的已知信息:\n" + "\n".join(context_parts)
        messages.insert(0, {'role': 'system', 'content': system_prompt})
    
    try:
        provider = data.get('provider', 'qwen')
        llm_factory.set_provider(provider)
        
        response = llm_factory.chat(messages)
        
        memory.add_message(session_id, 'assistant', response)
        
        return jsonify({
            'response': response,
            'session_id': session_id,
            'provider': provider
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/vision', methods=['POST'])
def vision_chat():
    data = request.json
    image_base64 = data.get('image')
    user_input = data.get('message', '')
    session_id = data.get('session_id') or session.get('session_id')
    
    if not image_base64:
        return jsonify({'error': 'No image provided'}), 400
    
    messages = [
        {'role': 'user', 'content': [
            {'type': 'text', 'text': user_input or '请描述这张图片'},
            {'type': 'image_url', 'image_url': {'url': f'data:image/jpeg;base64,{image_base64}'}}
        ]}
    ]
    
    try:
        provider = data.get('provider', 'qwen')
        llm_factory.set_provider(provider)
        
        response = llm_factory.chat(messages)
        
        memory.add_message(session_id, 'user', f'[图片] {user_input}')
        memory.add_message(session_id, 'assistant', response)
        
        return jsonify({'response': response})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/memory/facts', methods=['GET'])
def get_facts():
    session_id = request.args.get('session_id') or session.get('session_id')
    facts = memory.get_facts(session_id)
    return jsonify({'facts': facts})

@app.route('/api/memory/facts', methods=['POST'])
def store_fact():
    data = request.json
    session_id = data.get('session_id') or session.get('session_id')
    key = data.get('key')
    value = data.get('value')
    importance = data.get('importance', 1)
    
    if not key or not value:
        return jsonify({'error': 'Key and value required'}), 400
    
    memory.store_fact(session_id, key, value, importance)
    return jsonify({'success': True})

@app.route('/api/memory/clear', methods=['POST'])
def clear_memory():
    data = request.json
    session_id = data.get('session_id') or session.get('session_id')
    memory.clear_session(session_id)
    return jsonify({'success': True})

@app.route('/api/history', methods=['GET'])
def get_history():
    session_id = request.args.get('session_id') or session.get('session_id')
    history = memory.get_conversation_history(session_id, limit=50)
    return jsonify({'history': history})

@app.route('/api/sessions', methods=['GET'])
def get_sessions():
    sessions = memory.get_all_sessions()
    return jsonify({'sessions': sessions})

@app.route('/api/sessions', methods=['POST'])
def create_session():
    new_session_id = str(uuid.uuid4())
    return jsonify({'session_id': new_session_id})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
