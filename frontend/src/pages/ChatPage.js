import React, { useState, useEffect, useRef } from 'react';
import { useAuth } from '../hooks/useAuth';
import { chatAPI, handleAPIError } from '../services/api';

const ChatPage = () => {
  const { user, isAuthenticated } = useAuth();
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [currentSession, setCurrentSession] = useState(null);
  const [error, setError] = useState(null);
  const messagesEndRef = useRef(null);

  // Sample Indian financial questions for quick start
  const sampleQuestions = [
    "How much should I invest in PPF for tax saving?",
    "What's the difference between ELSS and NSC?",
    "Should I choose old or new tax regime?",
    "How to plan SIP for retirement at 60?",
    "Which health insurance is best for family?",
    "How to save tax under Section 80C?"
  ];

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  useEffect(() => {
    if (isAuthenticated) {
      initializeChat();
    }
  }, [isAuthenticated]);

  const initializeChat = async () => {
    try {
      // Create a new chat session
      const response = await chatAPI.createSession({
        title: `Chat ${new Date().toLocaleDateString('en-IN')}`
      });
      setCurrentSession(response.data);
      
      // Add welcome message
      setMessages([{
        id: 'welcome',
        type: 'assistant',
        content: `Namaste ${user?.full_name || 'Friend'}! 🙏\n\nI'm FinBot, your personal financial advisor for India. I can help you with:\n\n• Tax planning (Section 80C, 80D, etc.)\n• Investment advice (PPF, ELSS, Mutual Funds)\n• Insurance planning\n• Retirement strategies\n• And much more!\n\nWhat would you like to discuss today?`,
        timestamp: new Date(),
        personalization_applied: true
      }]);
    } catch (error) {
      console.error('Failed to initialize chat:', error);
      setError('Failed to start chat session. Please try again.');
    }
  };

  const sendMessage = async (messageText = inputMessage.trim()) => {
    if (!messageText || isLoading) return;

    const userMessage = {
      id: Date.now(),
      type: 'user',
      content: messageText,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);
    setError(null);

    try {
      const response = await chatAPI.sendMessage({
        content: messageText,
        session_id: currentSession?.id
      });

      const assistantMessage = {
        id: Date.now() + 1,
        type: 'assistant',
        content: response.data.assistant_message.content,
        timestamp: new Date(),
        personalization_applied: response.data.assistant_message.rag_context?.length > 0,
        confidence_score: response.data.assistant_message.confidence_score,
        model_used: response.data.assistant_message.model_used
      };

      setMessages(prev => [...prev, assistantMessage]);
      
      // Update session if needed
      if (response.data.session) {
        setCurrentSession(response.data.session);
      }

    } catch (error) {
      const errorInfo = handleAPIError(error);
      setError(errorInfo.message);
      
      // Add error message to chat
      const errorMessage = {
        id: Date.now() + 1,
        type: 'error',
        content: 'Sorry, I encountered an error. Please try again or contact support if the problem persists.',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const formatMessage = (content) => {
    // Format message content with Indian context highlighting
    return content
      .replace(/(₹[\d,]+)/g, '<span class="rupee">$1</span>')
      .replace(/(Section \d+[A-Z]*)/g, '<span class="font-semibold text-primary-600">$1</span>')
      .replace(/(PPF|ELSS|NSC|NPS|EPF|SIP)/g, '<span class="font-semibold text-secondary-600">$1</span>')
      .replace(/\n/g, '<br />');
  };

  if (!isAuthenticated) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center p-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Please Sign In</h2>
          <p className="text-gray-600 mb-6">You need to sign in to access the chat feature.</p>
          <a href="/auth" className="btn-primary">Sign In</a>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto py-6 px-4">
        {/* Header */}
        <div className="bg-white rounded-xl shadow-card p-6 mb-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="font-display font-bold text-2xl text-gray-900">
                FinBot Chat 🤖
              </h1>
              <p className="text-gray-600 mt-1">
                Your personalized financial advisor for India
              </p>
            </div>
            <div className="flex items-center space-x-2">
              <span className="px-3 py-1 bg-green-100 text-green-700 text-sm font-medium rounded-full">
                🟢 Online
              </span>
              {currentSession && (
                <span className="text-sm text-gray-500">
                  Session: {currentSession.id.slice(0, 8)}...
                </span>
              )}
            </div>
          </div>
        </div>

        {/* Chat Container */}
        <div className="bg-white rounded-xl shadow-card flex flex-col h-[600px]">
          {/* Messages Area */}
          <div className="flex-1 overflow-y-auto p-6 space-y-4 custom-scrollbar">
            {messages.map((message) => (
              <div
                key={message.id}
                className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
              >
                <div className={`max-w-xs lg:max-w-md ${
                  message.type === 'user' 
                    ? 'chat-bubble-user' 
                    : message.type === 'error'
                    ? 'bg-red-100 text-red-800 rounded-2xl px-4 py-2 border border-red-200'
                    : 'chat-bubble-bot'
                }`}>
                  {message.type === 'assistant' && (
                    <div className="flex items-center space-x-2 mb-2">
                      <span className="text-xs font-medium text-gray-500">FinBot</span>
                      {message.personalization_applied && (
                        <span className="px-2 py-1 bg-primary-100 text-primary-700 text-xs rounded-full">
                          🎯 Personalized
                        </span>
                      )}
                    </div>
                  )}
                  
                  <div 
                    dangerouslySetInnerHTML={{ 
                      __html: formatMessage(message.content) 
                    }}
                    className="leading-relaxed"
                  />
                  
                  <div className={`text-xs mt-2 ${
                    message.type === 'user' ? 'text-primary-200' : 'text-gray-400'
                  }`}>
                    {message.timestamp.toLocaleTimeString('en-IN', { 
                      hour: '2-digit', 
                      minute: '2-digit' 
                    })}
                  </div>
                </div>
              </div>
            ))}

            {isLoading && (
              <div className="flex justify-start">
                <div className="chat-bubble-bot">
                  <div className="flex items-center space-x-2">
                    <span className="text-xs font-medium text-gray-500">FinBot is thinking...</span>
                  </div>
                  <div className="typing-indicator mt-2">
                    <div className="typing-dot"></div>
                    <div className="typing-dot"></div>
                    <div className="typing-dot"></div>
                  </div>
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>

          {/* Quick Questions */}
          {messages.length <= 1 && (
            <div className="px-6 py-4 border-t border-gray-100">
              <p className="text-sm text-gray-600 mb-3">Quick questions to get started:</p>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {sampleQuestions.slice(0, 4).map((question, index) => (
                  <button
                    key={index}
                    onClick={() => sendMessage(question)}
                    className="text-left p-3 text-sm bg-gray-50 hover:bg-primary-50 hover:text-primary-700 rounded-lg transition-colors border border-gray-200 hover:border-primary-200"
                    disabled={isLoading}
                  >
                    {question}
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* Input Area */}
          <div className="border-t border-gray-100 p-6">
            {error && (
              <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm">
                {error}
              </div>
            )}
            
            <div className="flex space-x-4">
              <div className="flex-1">
                <textarea
                  value={inputMessage}
                  onChange={(e) => setInputMessage(e.target.value)}
                  onKeyPress={handleKeyPress}
                  placeholder="Ask me anything about Indian finances... (e.g., 'How to save tax under Section 80C?')"
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 resize-none"
                  rows="2"
                  disabled={isLoading}
                />
              </div>
              <button
                onClick={() => sendMessage()}
                disabled={!inputMessage.trim() || isLoading}
                className="px-6 py-3 bg-primary-500 text-white rounded-lg hover:bg-primary-600 disabled:opacity-50 disabled:cursor-not-allowed transition-colors font-medium"
              >
                {isLoading ? (
                  <svg className="animate-spin h-5 w-5" fill="none" viewBox="0 0 24 24">
                    <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" className="opacity-25"></circle>
                    <path fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" className="opacity-75"></path>
                  </svg>
                ) : (
                  'Send'
                )}
              </button>
            </div>
            
            <p className="text-xs text-gray-500 mt-2">
              💡 Tip: Ask specific questions about Indian investments, taxes, or financial planning for better advice.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChatPage;
