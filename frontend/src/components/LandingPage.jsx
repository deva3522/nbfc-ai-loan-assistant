import React from 'react';

const LandingPage = ({ onStart }) => {
    return (
        <div className="min-h-screen bg-gradient-to-br from-blue-900 to-slate-900 flex flex-col items-center justify-center text-white p-4">
            <div className="max-w-4xl w-full text-center space-y-8">
                <h1 className="text-6xl font-bold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-yellow-400 to-yellow-200">
                    Future of Lending
                </h1>
                <p className="text-xl text-gray-300 max-w-2xl mx-auto">
                    Experience the next generation of loan processing.
                    Instant approvals, AI-driven insights, and zero paperwork.
                </p>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-6 my-12">
                    <div className="p-6 bg-white/10 backdrop-blur-lg rounded-xl border border-white/20">
                        <div className="text-4xl mb-4">⚡</div>
                        <h3 className="text-xl font-semibold mb-2">Instant Decision</h3>
                        <p className="text-gray-400">Get your loan approved in minutes, not days.</p>
                    </div>
                    <div className="p-6 bg-white/10 backdrop-blur-lg rounded-xl border border-white/20">
                        <div className="text-4xl mb-4">🤖</div>
                        <h3 className="text-xl font-semibold mb-2">AI Powered</h3>
                        <p className="text-gray-400">Smart underwriting tailored to your profile.</p>
                    </div>
                    <div className="p-6 bg-white/10 backdrop-blur-lg rounded-xl border border-white/20">
                        <div className="text-4xl mb-4">📄</div>
                        <h3 className="text-xl font-semibold mb-2">Paperless</h3>
                        <p className="text-gray-400">100% digital journey from application to sanction.</p>
                    </div>
                </div>

                <button
                    onClick={onStart}
                    className="px-8 py-4 bg-yellow-500 hover:bg-yellow-400 text-black font-bold rounded-full text-lg transition-all transform hover:scale-105 shadow-lg hover:shadow-yellow-500/50"
                >
                    Apply for Loan Now
                </button>
            </div>
        </div>
    );
};

export default LandingPage;
