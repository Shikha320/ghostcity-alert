import React, { useState, useEffect } from 'react';
import { AlertTriangle, Mail, Phone, Check, Shield } from 'lucide-react';
import apiService from '../services/api';

const Alerts = () => {
  const [email, setEmail] = useState('');
  const [phone, setPhone] = useState('');
  const [activeSafetyAlerts, setActiveSafetyAlerts] = useState([]);
  const [statistics, setStatistics] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [subscribeSuccess, setSubscribeSuccess] = useState(false);

  // Fetch active safety alerts
  useEffect(() => {
    fetchActiveSafetyAlerts();
    fetchStatistics();
  }, []);

  const fetchActiveSafetyAlerts = async () => {
    try {
      const data = await apiService.getActiveAlerts(null, 10);
      setActiveSafetyAlerts(data);
    } catch (error) {
      console.error('Error fetching safety alerts:', error);
      // Fallback to mock data
      setActiveSafetyAlerts([
        {
          id: 1,
          risk: 'High',
          location: 'Downtown Market Area',
          description: 'Multiple reports of poor lighting, isolated streets, uneasy feeling from 50+ users',
          reports: 52,
          time: '2 hours ago',
          risk_score: 78,
          borderColor: 'border-l-orange-500',
          bgColor: 'bg-orange-500/5'
        },
        {
          id: 2,
          risk: 'Medium',
          location: 'East Industrial Zone',
          description: 'Moderate safety concerns - low crowd presence, few light posts',
          reports: 28,
          time: '4 hours ago',
          risk_score: 52,
          borderColor: 'border-l-yellow-500',
          bgColor: 'bg-yellow-500/5'
        },
        {
          id: 3,
          risk: 'Critical',
          location: 'North Dead Zone',
          description: 'CRITICAL: Multiple incidents reported, police advised, complete darkness after sunset',
          reports: 87,
          time: '30 minutes ago',
          risk_score: 92,
          borderColor: 'border-l-red-600',
          bgColor: 'bg-red-500/5'
        }
      ]);
    }
  };

  const fetchStatistics = async () => {
    try {
      const data = await apiService.getAlertStatistics();
      setStatistics(data);
    } catch (error) {
      console.error('Error fetching statistics:', error);
      // Mock statistics
      setStatistics({
        total_events: 1250,
        events_last_24h: 89,
        average_risk_score: 54,
        system_status: 'Operational',
        active_zones: 12,
        community_reports: 1847
      });
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setSubscribeSuccess(false);

    try {
      await apiService.subscribeToNotifications({
        email,
        phone,
        latitude: 0,
        longitude: 0,
        radius_km: 5,
        min_severity: 'Medium'
      });
      
      setSubscribeSuccess(true);
      setTimeout(() => setSubscribeSuccess(false), 5000);
      
      setEmail('');
      setPhone('');
    } catch (error) {
      console.error('Subscription error:', error);
      alert('Subscription feature coming soon! Stay tuned for real-time safety alerts.');
    } finally {
      setIsLoading(false);
    }
  };

  const getBorderColor = (risk) => {
    const riskLower = risk?.toLowerCase();
    if (riskLower === 'critical') return 'border-l-red-600';
    if (riskLower === 'high') return 'border-l-orange-500';
    if (riskLower === 'medium') return 'border-l-yellow-500';
    if (riskLower === 'low') return 'border-l-green-500';
    return 'border-l-gray-500';
  };

  const getBgColor = (risk) => {
    const riskLower = risk?.toLowerCase();
    if (riskLower === 'critical') return 'bg-red-500/5';
    if (riskLower === 'high') return 'bg-orange-500/5';
    if (riskLower === 'medium') return 'bg-yellow-500/5';
    if (riskLower === 'low') return 'bg-green-500/5';
    return 'bg-gray-500/5';
  };

  return (
    <div className="min-h-screen py-20 bg-slate-950">
      <div className="container mx-auto px-6">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-4xl md:text-5xl font-bold text-orange-400 mb-2">
            Safety Alerts
          </h1>
          <p className="text-gray-400 text-lg">
            Real-time high-risk zone notifications and safety intelligence
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Active Safety Alerts - Left Side */}
          <div className="lg:col-span-2">
            <h2 className="text-2xl font-bold text-white mb-6">Active Unsafe Zones</h2>
            
            <div className="space-y-4">
              {activeSafetyAlerts.length > 0 ? (
                activeSafetyAlerts.map((alert) => (
                  <div 
                    key={alert.id}
                    className={`${getBgColor(alert.risk)} ${getBorderColor(alert.risk)} border-l-4 bg-slate-800/40 backdrop-blur-sm border border-gray-800 rounded-xl p-6 hover:border-orange-400/30 transition-all duration-300`}
                  >
                    <div className="flex items-start justify-between mb-3">
                      <div className="flex items-center space-x-2">
                        <AlertTriangle className="w-5 h-5 text-white" />
                        <h3 className="text-white font-bold text-lg">{alert.risk} Risk</h3>
                        <span className="text-gray-400">• {alert.location}</span>
                      </div>
                    </div>
                    
                    <p className="text-gray-300 mb-4">{alert.description || `${alert.risk} safety risk in this area`}</p>
                    
                    <div className="flex flex-wrap gap-4 text-sm">
                      <span className="text-gray-400">
                        Reports: <span className="text-white font-medium">{alert.reports || 'N/A'}</span>
                      </span>
                      <span className="text-gray-400">
                        Last Updated: <span className="text-white font-medium">{alert.time}</span>
                      </span>
                      <span className="text-gray-400">
                        Risk Score: <span className="text-white font-medium">{alert.risk_score}/100</span>
                      </span>
                    </div>
                    
                    <div className="flex space-x-3 mt-4">
                      <button className="text-orange-400 hover:text-orange-300 text-sm font-medium transition-colors">
                        View on Map
                      </button>
                      <button className="text-gray-400 hover:text-white text-sm font-medium transition-colors">
                        Report Issue
                      </button>
                      <button className="text-gray-400 hover:text-white text-sm font-medium transition-colors">
                        Dismiss
                      </button>
                    </div>
                  </div>
                ))
              ) : (
                <div className="text-center py-12 bg-slate-800/40 rounded-xl">
                  <Shield className="w-12 h-12 text-green-500 mx-auto mb-4" />
                  <p className="text-gray-400 font-semibold">No Active Unsafe Zones</p>
                  <p className="text-gray-500 text-sm mt-2">Your area appears to be safe right now</p>
                </div>
              )}
            </div>
          </div>

          {/* Subscribe to Safety Alerts - Right Side */}
          <div className="lg:col-span-1">
            <div className="sticky top-24">
              <div className="bg-slate-800/60 backdrop-blur-sm border border-orange-500/30 rounded-2xl p-6">
                <h2 className="text-xl font-bold text-white mb-6">Get Safety Alerts</h2>
                
                <form onSubmit={handleSubmit} className="space-y-4">
                  <div>
                    <label className="block text-gray-300 mb-2 text-sm font-medium">
                      Email Address
                    </label>
                    <div className="relative">
                      <Mail className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-gray-500" />
                      <input
                        type="email"
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        placeholder="you@example.com"
                        className="w-full bg-slate-900 border border-gray-700 rounded-lg pl-10 pr-4 py-3 text-white text-sm focus:outline-none focus:border-orange-400 focus:ring-2 focus:ring-orange-400/50 transition-colors"
                        required
                      />
                    </div>
                  </div>

                  <div>
                    <label className="block text-gray-300 mb-2 text-sm font-medium">
                      Phone Number (SMS)
                    </label>
                    <div className="relative">
                      <Phone className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-gray-500" />
                      <input
                        type="tel"
                        value={phone}
                        onChange={(e) => setPhone(e.target.value)}
                        placeholder="+1 (555) 000-0000"
                        className="w-full bg-slate-900 border border-gray-700 rounded-lg pl-10 pr-4 py-3 text-white text-sm focus:outline-none focus:border-orange-400 focus:ring-2 focus:ring-orange-400/50 transition-colors"
                        required
                      />
                    </div>
                  </div>

                  <button
                    type="submit"
                    disabled={isLoading}
                    className="w-full bg-orange-500 hover:bg-orange-600 text-white px-6 py-3 rounded-lg font-semibold transition-all duration-300 transform hover:scale-105 shadow-lg shadow-orange-500/50 flex items-center justify-center space-x-2 disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    <AlertTriangle className="w-4 h-4" />
                    <span>{isLoading ? 'Setting Up...' : 'Enable Safety Alerts'}</span>
                  </button>
                  
                  {subscribeSuccess && (
                    <div className="mt-4 p-3 bg-green-500/20 border border-green-500/50 rounded-lg">
                      <p className="text-green-400 text-sm text-center">
                        ✓ Safety alerts enabled successfully!
                      </p>
                    </div>
                  )}
                </form>

                {/* Statistics Display */}
                {statistics && (
                  <div className="mt-6 pt-6 border-t border-orange-500/20">
                    <h3 className="text-white font-semibold mb-4 text-sm">System Statistics</h3>
                    <div className="grid grid-cols-2 gap-3">
                      <div className="bg-slate-900 rounded-lg p-3">
                        <p className="text-gray-400 text-xs">Total Reports</p>
                        <p className="text-orange-400 font-bold text-lg">{statistics.community_reports || statistics.total_events}</p>
                      </div>
                      <div className="bg-slate-900 rounded-lg p-3">
                        <p className="text-gray-400 text-xs">Last 24h</p>
                        <p className="text-white font-bold text-lg">{statistics.events_last_24h}</p>
                      </div>
                      <div className="bg-slate-900 rounded-lg p-3">
                        <p className="text-gray-400 text-xs">Avg Risk</p>
                        <p className="text-white font-bold text-lg">{statistics.average_risk_score}</p>
                      </div>
                      <div className="bg-slate-900 rounded-lg p-3">
                        <p className="text-gray-400 text-xs">Status</p>
                        <p className="text-green-400 font-bold text-sm">{statistics.system_status}</p>
                      </div>
                    </div>
                  </div>
                )}

                {/* Alert Features */}
                <div className="mt-6 pt-6 border-t border-orange-500/20">
                  <h3 className="text-white font-semibold mb-4 text-sm">Alert Features</h3>
                  <ul className="space-y-2">
                    <li className="flex items-center text-gray-300 text-sm">
                      <Check className="w-4 h-4 text-orange-400 mr-2 flex-shrink-0" />
                      Real-time alerts via SMS & email
                    </li>
                    <li className="flex items-center text-gray-300 text-sm">
                      <Check className="w-4 h-4 text-orange-400 mr-2 flex-shrink-0" />
                      Location-based notifications
                    </li>
                    <li className="flex items-center text-gray-300 text-sm">
                      <Check className="w-4 h-4 text-orange-400 mr-2 flex-shrink-0" />
                      High-risk zone entry warnings
                    </li>
                    <li className="flex items-center text-gray-300 text-sm">
                      <Check className="w-4 h-4 text-orange-400 mr-2 flex-shrink-0" />
                      Safe route recommendations
                    </li>
                  </ul>
                </div>

                {/* How It Works */}
                <div className="mt-6 pt-6 border-t border-orange-500/20">
                  <h3 className="text-white font-semibold mb-4 text-sm">How It Works</h3>
                  <ol className="space-y-3 text-sm">
                    <li className="flex">
                      <span className="text-orange-400 font-bold mr-3">1.</span>
                      <span className="text-gray-300">Users report safety concerns anonymously</span>
                    </li>
                    <li className="flex">
                      <span className="text-orange-400 font-bold mr-3">2.</span>
                      <span className="text-gray-300">AI analyzes patterns & risk scores zones</span>
                    </li>
                    <li className="flex">
                      <span className="text-orange-400 font-bold mr-3">3.</span>
                      <span className="text-gray-300">Real-time alerts sent to your phone</span>
                    </li>
                    <li className="flex">
                      <span className="text-orange-400 font-bold mr-3">4.</span>
                      <span className="text-gray-300">Get safer route recommendations</span>
                    </li>
                  </ol>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Alerts;
