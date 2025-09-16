import React from 'react';
import { Link } from 'react-router-dom';
import { ArrowRight, Shield, Zap, Target, TrendingUp, Users, Award } from 'lucide-react';

const HomePage = () => {
  const features = [
    {
      icon: Zap,
      title: 'AI-Powered Advice',
      description: 'Get instant, personalized financial guidance powered by advanced AI technology.',
    },
    {
      icon: Shield,
      title: 'Indian Tax Expertise',
      description: 'Specialized knowledge of Section 80C, 80D, ELSS, PPF, and Indian tax planning.',
    },
    {
      icon: Target,
      title: 'Goal-Based Planning',
      description: 'Create and track financial goals like home buying, retirement, and child education.',
    },
    {
      icon: TrendingUp,
      title: 'Investment Guidance',
      description: 'Expert advice on mutual funds, SIPs, stocks, and wealth creation strategies.',
    },
  ];

  const stats = [
    { number: '10K+', label: 'Happy Users' },
    { number: '₹50Cr+', label: 'Wealth Managed' },
    { number: '95%', label: 'Success Rate' },
    { number: '24/7', label: 'AI Support' },
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="bg-gradient-to-br from-primary-50 via-white to-secondary-50 py-20 px-4">
        <div className="max-w-7xl mx-auto text-center">
          <div className="max-w-4xl mx-auto">
            <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
              Your AI Financial Advisor for{' '}
              <span className="gradient-text">Smart India 🇮🇳</span>
            </h1>
            <p className="text-xl text-gray-600 mb-8 leading-relaxed">
              Get personalized financial advice tailored for Indian investors. From PPF to ELSS, 
              tax planning to wealth creation - your AI companion knows it all.
            </p>
            
            <div className="flex flex-col sm:flex-row gap-4 justify-center mb-12">
              <Link
                to="/auth"
                className="btn-primary px-8 py-4 text-lg font-semibold flex items-center justify-center space-x-2"
              >
                <span>Start Your Financial Journey</span>
                <ArrowRight size={20} />
              </Link>
              <Link
                to="/chat"
                className="btn-secondary px-8 py-4 text-lg font-semibold"
              >
                Try Demo Chat
              </Link>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-8 max-w-3xl mx-auto">
              {stats.map((stat, index) => (
                <div key={index} className="text-center">
                  <div className="text-3xl md:text-4xl font-bold text-primary-600 mb-2">
                    {stat.number}
                  </div>
                  <div className="text-gray-600 font-medium">{stat.label}</div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 px-4 bg-white">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-gray-900 mb-4">
              Why Choose FinBot for Your Financial Future?
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Built specifically for Indian investors with deep understanding of local markets, 
              regulations, and cultural financial practices.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {features.map((feature, index) => (
              <div
                key={index}
                className="card text-center hover:shadow-card-hover transition-all duration-300 transform hover:-translate-y-1"
              >
                <div className="w-16 h-16 mx-auto mb-4 bg-gradient-to-br from-primary-500 to-secondary-500 rounded-xl flex items-center justify-center">
                  <feature.icon className="text-white" size={32} />
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-3">
                  {feature.title}
                </h3>
                <p className="text-gray-600 leading-relaxed">
                  {feature.description}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Indian Features Section */}
      <section className="py-20 px-4 bg-gradient-to-r from-orange-50 to-green-50">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <h2 className="text-4xl font-bold text-gray-900 mb-6">
                Built for India, By Indians 🇮🇳
              </h2>
              <p className="text-lg text-gray-600 mb-8">
                Our AI understands the unique financial landscape of India - from traditional 
                investment schemes to modern fintech solutions.
              </p>
              
              <div className="space-y-4">
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-green-500 rounded-full mt-3"></div>
                  <div>
                    <h4 className="font-semibold text-gray-900">Tax Optimization</h4>
                    <p className="text-gray-600">Section 80C, 80D, LTCG, and more - maximize your savings</p>
                  </div>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-orange-500 rounded-full mt-3"></div>
                  <div>
                    <h4 className="font-semibold text-gray-900">Traditional + Modern</h4>
                    <p className="text-gray-600">PPF, NSC, FD alongside mutual funds, ETFs, and crypto</p>
                  </div>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-blue-500 rounded-full mt-3"></div>
                  <div>
                    <h4 className="font-semibold text-gray-900">Cultural Context</h4>
                    <p className="text-gray-600">Joint family planning, marriage expenses, and cultural goals</p>
                  </div>
                </div>
              </div>
            </div>
            
            <div className="relative">
              <div className="bg-white rounded-2xl shadow-2xl p-8 transform rotate-1">
                <div className="text-center mb-6">
                  <div className="w-16 h-16 mx-auto bg-gradient-to-br from-primary-500 to-secondary-500 rounded-xl flex items-center justify-center mb-4">
                    <span className="text-white font-bold text-2xl">₹</span>
                  </div>
                  <h3 className="text-xl font-semibold text-gray-900">Your Financial Goals</h3>
                </div>
                <div className="space-y-3 text-sm">
                  <div className="flex justify-between p-3 bg-green-50 rounded-lg">
                    <span>Emergency Fund</span>
                    <span className="font-semibold text-green-600">✓ ₹3L</span>
                  </div>
                  <div className="flex justify-between p-3 bg-blue-50 rounded-lg">
                    <span>Home Down Payment</span>
                    <span className="font-semibold text-blue-600">⏳ ₹25L</span>
                  </div>
                  <div className="flex justify-between p-3 bg-orange-50 rounded-lg">
                    <span>Child Education</span>
                    <span className="font-semibold text-orange-600">📈 ₹50L</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 px-4 bg-gray-900">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-4xl font-bold text-white mb-6">
            Ready to Transform Your Financial Future?
          </h2>
          <p className="text-xl text-gray-300 mb-8">
            Join thousands of Indians who are already building wealth with AI-powered guidance.
          </p>
          <Link
            to="/auth"
            className="btn-primary px-8 py-4 text-lg font-semibold inline-flex items-center space-x-2"
          >
            <span>Get Started for Free</span>
            <ArrowRight size={20} />
          </Link>
          <p className="text-gray-400 mt-4 text-sm">
            No credit card required • Indian financial expertise included
          </p>
        </div>
      </section>
    </div>
  );
};

export default HomePage;
