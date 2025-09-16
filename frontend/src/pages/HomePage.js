import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';

const HomePage = () => {
  const { isAuthenticated } = useAuth();

  const features = [
    {
      icon: '🇮🇳',
      title: 'Indian Financial Context',
      description: 'Specialized advice for PPF, ELSS, Section 80C, NPS, and other Indian investment instruments.',
      highlights: ['PPF & EPF Planning', 'Section 80C Optimization', 'ELSS vs NSC Guidance']
    },
    {
      icon: '🎯',
      title: 'Personalized Recommendations',
      description: 'AI learns from your financial decisions and adapts advice based on your age, income, and goals.',
      highlights: ['Age-based Planning', 'Income-specific Advice', 'Goal-oriented Strategy']
    },
    {
      icon: '💰',
      title: 'Tax Optimization',
      description: 'Smart tax planning with Indian regulations, from basic deductions to advanced strategies.',
      highlights: ['Tax Slab Optimization', 'Investment Planning', 'Deduction Maximization']
    },
    {
      icon: '🏦',
      title: 'Banking & Digital Payments',
      description: 'Navigate the Indian banking system, UPI, and digital financial ecosystem with confidence.',
      highlights: ['UPI & Digital Payments', 'Bank Account Types', 'Credit Card Guidance']
    },
    {
      icon: '📊',
      title: 'Investment Planning',
      description: 'From mutual funds to real estate, get personalized investment advice for Indian markets.',
      highlights: ['SIP Planning', 'Mutual Fund Selection', 'Portfolio Diversification']
    },
    {
      icon: '🛡️',
      title: 'Insurance & Protection',
      description: 'Comprehensive insurance planning including health, term life, and motor insurance in India.',
      highlights: ['Health Insurance', 'Term Life Planning', 'Claim Optimization']
    }
  ];

  const testimonials = [
    {
      name: 'Priya Sharma',
      location: 'Mumbai',
      text: 'FinBot helped me optimize my Section 80C investments and saved ₹40,000 in taxes this year!',
      avatar: 'PS'
    },
    {
      name: 'Rajesh Kumar',
      location: 'Bangalore',
      text: 'The personalized SIP recommendations perfectly matched my risk tolerance and goals.',
      avatar: 'RK'
    },
    {
      name: 'Anita Gupta',
      location: 'Delhi',
      text: 'Finally, financial advice that understands Indian family obligations and planning needs.',
      avatar: 'AG'
    }
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-br from-primary-50 via-white to-secondary-50">
        <div className="absolute inset-0 bg-grid-pattern opacity-5"></div>
        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
          <div className="text-center">
            <h1 className="font-display font-bold text-4xl md:text-6xl text-gray-900 mb-6 animate-fade-in">
              Your Personal
              <span className="block text-transparent bg-clip-text bg-gradient-to-r from-primary-600 to-secondary-600">
                Financial Advisor
              </span>
              <span className="block text-2xl md:text-3xl text-gray-600 mt-2">
                for India 🇮🇳
              </span>
            </h1>
            
            <p className="text-xl md:text-2xl text-gray-600 mb-12 max-w-4xl mx-auto leading-relaxed animate-slide-up">
              Get personalized financial advice tailored for Indian markets. From PPF to ELSS, 
              tax planning to retirement - FinBot understands your unique financial journey.
            </p>

            <div className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-16 animate-bounce-in">
              {isAuthenticated ? (
                <Link to="/chat" className="btn-primary text-lg px-8 py-4">
                  Start Chatting 💬
                </Link>
              ) : (
                <Link to="/auth" className="btn-primary text-lg px-8 py-4">
                  Get Started Free 🚀
                </Link>
              )}
              
              <div className="flex items-center space-x-2 text-sm text-gray-500">
                <svg className="w-5 h-5 text-green-500" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                </svg>
                <span>Free • No credit card required • Instant setup</span>
              </div>
            </div>

            {/* Quick Stats */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
              <div className="animate-fade-in">
                <div className="text-3xl font-bold text-primary-600">₹1L+</div>
                <div className="text-sm text-gray-600">Tax savings helped</div>
              </div>
              <div className="animate-fade-in" style={{ animationDelay: '0.1s' }}>
                <div className="text-3xl font-bold text-secondary-600">50+</div>
                <div className="text-sm text-gray-600">Investment options</div>
              </div>
              <div className="animate-fade-in" style={{ animationDelay: '0.2s' }}>
                <div className="text-3xl font-bold text-accent-600">24/7</div>
                <div className="text-sm text-gray-600">AI assistance</div>
              </div>
              <div className="animate-fade-in" style={{ animationDelay: '0.3s' }}>
                <div className="text-3xl font-bold text-primary-600">100%</div>
                <div className="text-sm text-gray-600">Indian context</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="font-display font-bold text-3xl md:text-4xl text-gray-900 mb-4">
              Why Choose FinBot for India? 🇮🇳
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Built specifically for Indian financial ecosystem with deep understanding of local regulations, 
              cultural needs, and investment opportunities.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {features.map((feature, index) => (
              <div
                key={index}
                className="card-indian p-8 text-center group hover:scale-105 transition-all duration-300"
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <div className="text-4xl mb-4">{feature.icon}</div>
                <h3 className="font-display font-semibold text-xl text-gray-900 mb-3">
                  {feature.title}
                </h3>
                <p className="text-gray-600 mb-4 leading-relaxed">
                  {feature.description}
                </p>
                <div className="space-y-2">
                  {feature.highlights.map((highlight, idx) => (
                    <div key={idx} className="flex items-center justify-center space-x-2 text-sm text-primary-600">
                      <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                      </svg>
                      <span>{highlight}</span>
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section className="py-20 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="font-display font-bold text-3xl md:text-4xl text-gray-900 mb-4">
              How FinBot Works 🤖
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Simple 3-step process to get personalized financial advice tailored for your unique situation.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl font-bold text-primary-600">1</span>
              </div>
              <h3 className="font-display font-semibold text-xl text-gray-900 mb-3">
                Tell Us About Yourself
              </h3>
              <p className="text-gray-600">
                Share your age, income, goals, and current financial situation. 
                Our AI builds your personalized financial profile.
              </p>
            </div>

            <div className="text-center">
              <div className="w-16 h-16 bg-secondary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl font-bold text-secondary-600">2</span>
              </div>
              <h3 className="font-display font-semibold text-xl text-gray-900 mb-3">
                Ask Your Questions
              </h3>
              <p className="text-gray-600">
                Chat naturally about your financial concerns. Ask about investments, 
                taxes, insurance, or any money matter.
              </p>
            </div>

            <div className="text-center">
              <div className="w-16 h-16 bg-accent-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl font-bold text-accent-600">3</span>
              </div>
              <h3 className="font-display font-semibold text-xl text-gray-900 mb-3">
                Get Personalized Advice
              </h3>
              <p className="text-gray-600">
                Receive tailored recommendations with specific Indian instruments, 
                amounts, and actionable next steps.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Testimonials Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="font-display font-bold text-3xl md:text-4xl text-gray-900 mb-4">
              What Indians Are Saying 💬
            </h2>
            <p className="text-xl text-gray-600">
              Real experiences from users across India
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {testimonials.map((testimonial, index) => (
              <div key={index} className="card p-6 text-center">
                <div className="w-12 h-12 bg-gradient-to-br from-primary-400 to-secondary-500 rounded-full flex items-center justify-center mx-auto mb-4">
                  <span className="text-white font-semibold text-sm">{testimonial.avatar}</span>
                </div>
                <p className="text-gray-600 mb-4 italic">"{testimonial.text}"</p>
                <div className="font-semibold text-gray-900">{testimonial.name}</div>
                <div className="text-sm text-gray-500">{testimonial.location}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gradient-to-r from-primary-600 to-secondary-600 text-white">
        <div className="max-w-4xl mx-auto text-center px-4 sm:px-6 lg:px-8">
          <h2 className="font-display font-bold text-3xl md:text-4xl mb-6">
            Ready to Take Control of Your Finances? 🚀
          </h2>
          <p className="text-xl mb-8 opacity-90">
            Join thousands of Indians who are building wealth with personalized AI guidance.
          </p>
          
          {isAuthenticated ? (
            <Link to="/chat" className="inline-block bg-white text-primary-600 hover:bg-gray-100 font-semibold px-8 py-4 rounded-lg text-lg transition-all duration-200 transform hover:scale-105">
              Start Chatting Now 💬
            </Link>
          ) : (
            <Link to="/auth" className="inline-block bg-white text-primary-600 hover:bg-gray-100 font-semibold px-8 py-4 rounded-lg text-lg transition-all duration-200 transform hover:scale-105">
              Get Started Free Today 🎯
            </Link>
          )}
          
          <p className="text-sm mt-4 opacity-75">
            No spam, no hidden costs, no lengthy forms. Just smart financial advice.
          </p>
        </div>
      </section>
    </div>
  );
};

export default HomePage;
