import React, { useState, useEffect, useCallback } from 'react';
import ReactFlow, { Background, Controls } from 'reactflow';
import 'reactflow/dist/style.css';

const initialNodes = [
  { id: '1', data: { label: 'Agent Start' }, position: { x: 250, y: 5 }, type: 'input' },
];

export default function App() {
  const [nodes, setNodes] = useState(initialNodes);

  // This is where you will handle real-time updates from your FastAPI backend
  useEffect(() => {
    const socket = new WebSocket('ws://localhost:8000/ws/stream');
    
    socket.onmessage = (event) => {
      console.log("New Agent State:", event.data);
      // Logic to add new nodes to the graph goes here
    };

    return () => socket.close();
  }, []);

  return (
    <div style={{ width: '100vw', height: '100vh', background: '#1a1a1a' }}>
      <h1 style={{ color: 'white', position: 'absolute', zIndex: 4, left: '20px' }}>
        LLM Observability Engine
      </h1>
      <ReactFlow nodes={nodes} fitView>
        <Background color="#333" gap={16} />
        <Controls />
      </ReactFlow>
    </div>
  );
}
