import React, { useState } from 'react';
import LandingPage from './components/LandingPage';
import ChatInterface from './components/ChatInterface';

function App() {
    const [started, setStarted] = useState(false);

    return (
        <div className="font-sans antialiased">
            {!started ? (
                <LandingPage onStart={() => setStarted(true)} />
            ) : (
                <ChatInterface />
            )}
        </div>
    );
}

export default App;
