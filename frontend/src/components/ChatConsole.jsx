import React from 'react';

export default function ChatConsole({ query, setQuery, conversation, loading, onExecute }) {
  return (
    <section className="terminal-panel">
      <div className="terminal-body">
        {conversation.map((node, index) => (
          <div key={index} className={`message-row ${node.role === 'user' ? 'row-user' : 'row-bot'}`}>
            <div className="avatar">{node.role === 'user' ? 'USR' : 'SYS'}</div>
            <div className="speech-bubble">
              <p style={{ whiteSpace: 'pre-wrap', margin: 0 }}>{node.msg}</p>
            </div>
          </div>
        ))}
        {loading && (
          <div className="message-row row-bot processing-pulse">
            <div className="avatar flashing">...</div>
            <div className="speech-bubble">Traversing vector space matrices & running LLM synthesis...</div>
          </div>
        )}
      </div>

      <form onSubmit={onExecute} className="terminal-dock">
        <input 
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Query corporate data indices via tokenized embedding models..." 
          disabled={loading}
        />
        <button type="submit" disabled={loading}>Query Core</button>
      </form>
    </section>
  );
}