import React from 'react';

export default function VectorInspector({ retrievedContexts }) {
  return (
    <section className="inspector-panel">
      <div className="inspector-title">
        <h3>RAG Injected Context Inspector</h3>
        <span>Verifiable source chunks currently matched in ChromaDB space</span>
      </div>
      <div className="inspector-body">
        {retrievedContexts.length === 0 ? (
          <div className="unhydrated-state">
            <p>Await search request parameters to inspect raw underlying vector telemetry structures.</p>
          </div>
        ) : (
          retrievedContexts.map((textChunk, sliceIndex) => (
            <div key={sliceIndex} className="vector-chunk-card">
              <div className="chunk-header">
                <span>VECTOR_SPACE_SOURCE_NODE_{sliceIndex + 1}</span>
                <span className="pill-metric">Cosine Match</span>
              </div>
              <div className="chunk-content">
                <pre>{textChunk}</pre>
              </div>
            </div>
          ))
        )}
      </div>
    </section>
  );
}