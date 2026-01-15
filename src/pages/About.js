import React from 'react';
import { Users, Cpu, Zap, AlertTriangle, Shield, Eye, MapPin, Lightbulb } from 'lucide-react';

const About = () => {
  const dataFlowPipeline = [
    {
      icon: Users,
      title: 'Crowd-Sourced Reports',
      description: 'Users anonymously report unsafe zones - poor lighting, low crowds, uneasy feelings'
    },
    {
      icon: Cpu,
      title: 'AI Risk Analysis',
      description: 'Machine learning models analyze patterns across time, location, and frequency'
    },
    {
      icon: Eye,
      title: 'Heatmap Generation',
      description: 'Real-time visualization of safety zones with day/night differentiation'
    },
    {
      icon: AlertTriangle,
      title: 'Alert Distribution',
      description: 'Instant notifications via SMS, email, and in-app alerts when entering high-risk zones'
    }
  ];

  const coreMissions = [
    {
      title: 'Transform Fear Into Data',
      description: 'Convert human fear and discomfort into measurable safety intelligence through collective experience'
    },
    {
      title: 'Empower Vulnerable Groups',
      description: 'Specially designed for women, night-shift workers, delivery agents, and students'
    },
    {
      title: 'Safe Routes Over Shortest',
      description: 'Prioritize user safety over distance - recommend the safest path, not the fastest'
    },
    {
      title: 'Real-Time Awareness',
      description: 'Provide actionable insights before harm occurs, not after personal experience'
    }
  ];

  return (
    <div className="min-h-screen py-20 bg-slate-950">
      <div className="container mx-auto px-6">
        {/* Header */}
        <div className="text-center mb-16">
          <h1 className="text-4xl md:text-6xl font-bold text-orange-400 mb-4">
            About GhostCity Alert
          </h1>
          <p className="text-gray-400 text-lg md:text-xl max-w-3xl mx-auto">
            An AI-powered safety intelligence platform that identifies unsafe 'dead zones' in cities using crowd-sourced human experiences. We transform collective fear into measurable safety data.
          </p>
        </div>

        {/* Problem Statement Section */}
        <div className="mb-20 bg-red-500/10 border border-red-500/30 rounded-2xl p-8">
          <h2 className="text-2xl font-bold text-red-400 mb-4">The Problem</h2>
          <p className="text-gray-300 leading-relaxed">
            Many areas appear safe during the day but become isolated, poorly lit, and unsafe at night. Existing navigation platforms focus only on distance and time, completely ignoring human safety and emotional risk perception. Women, night-shift workers, students, and delivery agents are especially vulnerable. Awareness of unsafe zones usually comes after personal experience—sometimes leading to irreversible harm.
          </p>
        </div>

        {/* Solution Section */}
        <div className="mb-20 bg-green-500/10 border border-green-500/30 rounded-2xl p-8">
          <h2 className="text-2xl font-bold text-green-400 mb-4">Our Solution</h2>
          <p className="text-gray-300 leading-relaxed">
            GhostCity Alert transforms how people navigate cities at night. By harnessing collective intelligence from anonymous safety reports, we create dynamic risk assessments that evolve in real-time. Our platform doesn't just warn you of danger—it actively guides you toward safer alternatives.
          </p>
        </div>

        {/* AI Pipeline Section */}
        <div className="mb-20">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">How It Works</h2>
            <p className="text-gray-400 text-lg">
              Our intelligent pipeline transforms crowd-sourced experiences into actionable safety intelligence
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
            {dataFlowPipeline.map((item, index) => {
              const Icon = item.icon;
              return (
                <div 
                  key={index}
                  className="bg-slate-800/40 backdrop-blur-sm border border-orange-500/20 rounded-xl p-6 hover:border-orange-400 transition-all duration-300 hover:transform hover:scale-105"
                >
                  <div className="bg-orange-500/10 w-14 h-14 rounded-xl flex items-center justify-center mb-4 border border-orange-500/30">
                    <Icon className="w-7 h-7 text-orange-400" />
                  </div>
                  <h3 className="text-white font-bold text-lg mb-2">{item.title}</h3>
                  <p className="text-gray-400 text-sm leading-relaxed">{item.description}</p>
                </div>
              );
            })}
          </div>
        </div>

        {/* Core Features Section */}
        <div className="mb-20">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">Core Features</h2>
            <p className="text-gray-400 text-lg">
              Powered by crowd-sourced intelligence and advanced AI
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div className="bg-slate-800/40 backdrop-blur-sm border border-orange-500/20 rounded-xl p-8 hover:border-orange-400 transition-all duration-300">
              <MapPin className="w-8 h-8 text-orange-400 mb-4" />
              <h3 className="text-white font-bold text-xl mb-3">Crowd-Sourced Safety Reports</h3>
              <p className="text-gray-400 leading-relaxed">Anonymous reports of poor lighting, no crowds, police absence, and uneasy feelings. Every report strengthens the collective safety database.</p>
            </div>

            <div className="bg-slate-800/40 backdrop-blur-sm border border-orange-500/20 rounded-xl p-8 hover:border-orange-400 transition-all duration-300">
              <Cpu className="w-8 h-8 text-orange-400 mb-4" />
              <h3 className="text-white font-bold text-xl mb-3">Dynamic Risk Scoring</h3>
              <p className="text-gray-400 leading-relaxed">AI algorithms analyze time, frequency, and location patterns to calculate precise risk scores that update in real-time.</p>
            </div>

            <div className="bg-slate-800/40 backdrop-blur-sm border border-orange-500/20 rounded-xl p-8 hover:border-orange-400 transition-all duration-300">
              <Eye className="w-8 h-8 text-orange-400 mb-4" />
              <h3 className="text-white font-bold text-xl mb-3">Time-Based Safety Heatmaps</h3>
              <p className="text-gray-400 leading-relaxed">Visual heatmaps showing dramatic day vs night safety variations. Switch between daytime and nighttime views to understand when zones become dangerous.</p>
            </div>

            <div className="bg-slate-800/40 backdrop-blur-sm border border-orange-500/20 rounded-xl p-8 hover:border-orange-400 transition-all duration-300">
              <Shield className="w-8 h-8 text-orange-400 mb-4" />
              <h3 className="text-white font-bold text-xl mb-3">Safe Route Navigation</h3>
              <p className="text-gray-400 leading-relaxed">Instead of the shortest route, get recommendations for the safest path. Real-time alerts notify you when entering high-risk zones.</p>
            </div>
          </div>
        </div>

        {/* Core Missions */}
        <div className="mb-20">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">Our Core Missions</h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {coreMissions.map((mission, index) => (
              <div 
                key={index}
                className="bg-gradient-to-br from-orange-500/10 to-red-500/10 backdrop-blur-sm border border-orange-500/30 rounded-xl p-6"
              >
                <div className="flex items-start gap-4">
                  <Lightbulb className="w-6 h-6 text-orange-400 flex-shrink-0 mt-1" />
                  <div>
                    <h3 className="text-white font-bold text-lg mb-2">{mission.title}</h3>
                    <p className="text-gray-400">{mission.description}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Target Users Section */}
        <div className="mb-20">
          <div className="text-center mb-12">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">Who We Serve</h2>
            <p className="text-gray-400 text-lg">GhostCity Alert is designed for vulnerable groups who deserve to feel safe</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {[
              { emoji: '👩', group: 'Women', desc: 'Navigate confidently at any time' },
              { emoji: '🚗', group: 'Delivery Workers', desc: 'Safe routes for night deliveries' },
              { emoji: '🎓', group: 'Students', desc: 'Peace of mind commuting home late' },
              { emoji: '🌙', group: 'Night Shift Workers', desc: 'Safety for all shift hours' }
            ].map((user, idx) => (
              <div key={idx} className="bg-slate-800/40 border border-orange-500/20 rounded-xl p-6 text-center hover:border-orange-400 transition-colors">
                <div className="text-5xl mb-3">{user.emoji}</div>
                <h4 className="text-white font-bold mb-2">{user.group}</h4>
                <p className="text-gray-400 text-sm">{user.desc}</p>
              </div>
            ))}
          </div>
        </div>

        {/* Call to Action */}
        <div className="relative rounded-2xl overflow-hidden bg-gradient-to-br from-orange-600/20 to-red-600/20 border border-orange-500/30 p-12 text-center">
          <div className="absolute inset-0 opacity-5">
            <div className="absolute inset-0" style={{
              backgroundImage: 'radial-gradient(circle at 2px 2px, white 1px, transparent 0)',
              backgroundSize: '40px 40px'
            }}></div>
          </div>
          
          <div className="relative z-10">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
              Join Our Safety Movement
            </h2>
            <p className="text-gray-300 text-lg max-w-2xl mx-auto mb-8">
              Help us build smarter, safer cities where everyone can navigate confidently, anytime.
            </p>
            
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
              <button className="bg-orange-500 hover:bg-orange-600 text-white px-8 py-4 rounded-lg font-semibold transition-all duration-300 transform hover:scale-105 shadow-lg shadow-orange-500/50">
                Get Started Today
              </button>
              <a 
                href="https://github.com/ghostcity" 
                target="_blank" 
                rel="noopener noreferrer"
                className="bg-transparent border-2 border-orange-400 hover:bg-orange-500/10 text-orange-400 px-8 py-4 rounded-lg font-semibold transition-all duration-300"
              >
                GitHub Repository
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default About;
