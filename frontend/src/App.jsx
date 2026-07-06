import React, { useState } from 'react';
import ChatConsole from './components/ChatConsole';
import VectorInspector from './components/VectorInspector';
import './App.css';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000';

export default function App() {
  const [query, setQuery] = useState('');
  const [conversation, setConversation] = useState([
    { role: 'system', msg: 'System Interface Secured. Vector space indices parsed and live.' }
  ]);
  const [retrievedContexts, setRetrievedContexts] = useState([]);
  const [loading, setLoading] = useState(false);

  const handlePipelineSubmission = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    const userMessage = query;
    setConversation(prev => [...prev, { role: 'user', msg: userMessage }]);
    setQuery('');
    setLoading(true);

    try {
      // Connects to your decoupled FastAPI layered architecture endpoint path
      const targetUrl = `${API_BASE_URL}/api/v1/knowledge-engine/chat`;
      const payloadConfig = {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: userMessage })
      };

      const response = await fetch(targetUrl, payloadConfig);
      if (!response.ok) throw new Error(`Gateway returned exception code: ${response.status}`);

      const dataPayload = await response.json();

      setConversation(prev => [...prev, { role: 'system', msg: dataPayload.answer }]);
      setRetrievedContexts(dataPayload.retrieved_contexts || []);
    } catch (err) {
      setConversation(prev => [...prev, { role: 'system', msg: `Pipeline Error: ${err.message}. Check if your backend app layer is running.` }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="enterprise-layout">
      {/* Structural Sidebar Navigation */}
      <aside className="sidebar-nav">
        <div className="branding-node">
          <div className="status-indicator online"></div>
          <h3>NexusTech Neural Core</h3>
        </div>
        <div className="menu-tree">
          <button className="menu-node active">Base Directory Matrix</button>
        </div>
      </aside>

      {/* Main Grid View */}
      <main className="dashboard-grid">
        <ChatConsole 
          query={query} 
          setQuery={setQuery} 
          conversation={conversation} 
          loading={loading} 
          onExecute={handlePipelineSubmission} 
        />
        <VectorInspector 
          retrievedContexts={retrievedContexts} 
        />
      </main>
    </div>
  );
}
