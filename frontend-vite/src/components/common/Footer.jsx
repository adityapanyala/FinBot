import React from 'react';
import { Heart, MapPin } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-gray-900 text-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          {/* Brand */}
          <div className="col-span-1 md:col-span-2">
            <div className="flex items-center space-x-2 mb-4">
              <div className="w-10 h-10 bg-gradient-to-br from-primary-500 to-secondary-500 rounded-xl flex items-center justify-center">
                <span className="text-white font-bold text-xl">₹</span>
              </div>
              <span className="font-display font-bold text-2xl">FinBot</span>
            </div>
            <p className="text-gray-300 mb-4 max-w-md">
              Your AI-powered financial advisor specialized for Indian users. Get personalized 
              advice on investments, tax planning, and wealth management.
            </p>
            <div className="flex items-center space-x-2 text-sm text-gray-400">
              <Heart size={16} className="text-red-500" />
              <span>Made with love for India</span>
              <span className="text-2xl">🇮🇳</span>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h3 className="font-semibold text-lg mb-4">Quick Links</h3>
            <ul className="space-y-2 text-gray-300">
              <li><a href="#" className="hover:text-primary-400 transition-colors">PPF Calculator</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">ELSS Funds</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">Tax Planning</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">SIP Calculator</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">Investment Guide</a></li>
            </ul>
          </div>

          {/* Features */}
          <div>
            <h3 className="font-semibold text-lg mb-4">Features</h3>
            <ul className="space-y-2 text-gray-300">
              <li><a href="#" className="hover:text-primary-400 transition-colors">AI Chat Advisor</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">Portfolio Analysis</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">Goal Planning</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">Risk Assessment</a></li>
              <li><a href="#" className="hover:text-primary-400 transition-colors">Market Insights</a></li>
            </ul>
          </div>
        </div>

        {/* Bottom Section */}
        <div className="mt-12 pt-8 border-t border-gray-800">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="text-gray-400 text-sm mb-4 md:mb-0">
              © 2024 FinBot. All rights reserved. Built for Indian investors.
            </div>
            <div className="flex items-center space-x-4 text-sm text-gray-400">
              <a href="#" className="hover:text-primary-400 transition-colors">Privacy Policy</a>
              <span>•</span>
              <a href="#" className="hover:text-primary-400 transition-colors">Terms of Service</a>
              <span>•</span>
              <div className="flex items-center space-x-1">
                <MapPin size={14} />
                <span>India</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
