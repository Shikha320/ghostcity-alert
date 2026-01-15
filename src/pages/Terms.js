import React from "react";
import Footer from "../components/Footer";

function Terms() {
  return (
    <div className="min-h-screen py-20 bg-slate-950">
      <div className="max-w-4xl mx-auto px-4">
        <h1 className="text-4xl font-bold text-orange-400 mb-2">
          Terms and Conditions
        </h1>
        <p className="text-sm text-gray-400 mb-8">
          Last Updated: January 2026 | GhostCity Alert
        </p>

        <div className="bg-slate-800/40 backdrop-blur-sm border border-orange-500/20 rounded-lg shadow-lg p-8 space-y-8 text-gray-300">
          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              1. Acceptance of Terms
            </h2>
            <p className="leading-relaxed">
              By accessing or using GhostCity Alert's safety intelligence platform ("Service"), you agree to be bound by these Terms and Conditions. If you do not agree to these Terms, please do not use our Service. These Terms constitute a legally binding agreement between you and GhostCity Alert.
            </p>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              2. Description of Service
            </h2>
            <p className="leading-relaxed mb-3">
              GhostCity Alert provides an urban safety intelligence platform including:
            </p>
            <ul className="list-disc list-inside space-y-2 ml-4">
              <li>Crowd-sourced safety reporting system</li>
              <li>Dynamic risk assessment and scoring</li>
              <li>Time-based safety heatmaps (day/night)</li>
              <li>Real-time safety alerts and notifications</li>
              <li>Safe route recommendations</li>
              <li>AI-powered safety chatbot</li>
              <li>Historical safety analytics</li>
            </ul>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              3. User Responsibilities
            </h2>
            <p className="leading-relaxed mb-3">
              As a user of GhostCity Alert, you agree to:
            </p>
            <ul className="list-disc list-inside space-y-2 ml-4">
              <li>Provide accurate information when reporting unsafe zones</li>
              <li>Report only genuine safety concerns</li>
              <li>Not use the platform for harassment or false reports</li>
              <li>Not disclose private information when reporting</li>
              <li>Accept responsibility for your own safety decisions</li>
              <li>Comply with all local laws and regulations</li>
            </ul>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              4. Limitations of Liability
            </h2>
            <p className="leading-relaxed">
              GhostCity Alert provides safety data based on crowd-sourced reports and AI analysis. We cannot guarantee 100% accuracy. Users must use their own judgment and take additional safety precautions. We are NOT liable for:
            </p>
            <ul className="list-disc list-inside space-y-2 ml-4 mt-3">
              <li>Personal injury or harm resulting from platform use</li>
              <li>Incomplete or inaccurate safety data</li>
              <li>Third-party content or actions</li>
              <li>Service interruptions or technical issues</li>
              <li>Loss of data or account information</li>
            </ul>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              5. Acceptable Use Policy
            </h2>
            <p className="leading-relaxed mb-3">
              You agree NOT to:
            </p>
            <ul className="list-disc list-inside space-y-2 ml-4">
              <li>Submit false or misleading safety reports</li>
              <li>Use the platform for harassment or abuse</li>
              <li>Attempt to hack or disrupt the service</li>
              <li>Share others' personal information</li>
              <li>Use the platform for commercial purposes without permission</li>
              <li>Spam or flood the system with duplicate reports</li>
            </ul>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              6. Safety Data Usage
            </h2>
            <div className="space-y-4">
              <div>
                <h3 className="text-lg font-semibold text-white mb-2">Crowd-Sourced Reports</h3>
                <p className="leading-relaxed">Your anonymous safety reports help create collective intelligence. By reporting, you understand this data helps others stay safe.</p>
              </div>
              <div>
                <h3 className="text-lg font-semibold text-white mb-2">Research & Improvement</h3>
                <p className="leading-relaxed">We may use aggregated, anonymized data for safety research and algorithm improvement.</p>
              </div>
              <div>
                <h3 className="text-lg font-semibold text-white mb-2">Community Benefit</h3>
                <p className="leading-relaxed">All data benefits the community. We will never sell individual user data.</p>
              </div>
            </div>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              7. Intellectual Property
            </h2>
            <p className="leading-relaxed">
              All GhostCity Alert software, design, and content are proprietary and protected by international copyright laws. You may use the Service for personal, non-commercial purposes only.
            </p>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              8. Termination
            </h2>
            <p className="leading-relaxed">
              We reserve the right to terminate or suspend your account if you violate these Terms. Upon termination, your right to use the Service ceases immediately.
            </p>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              9. Governing Law
            </h2>
            <p className="leading-relaxed">
              These Terms are governed by applicable local laws. Any disputes shall be resolved through appropriate legal channels.
            </p>
          </section>

          <section>
            <h2 className="text-2xl font-semibold text-orange-400 mb-4">
              10. Contact Us
            </h2>
            <p className="leading-relaxed">
              For questions about these Terms:
            </p>
            <p className="mt-3">
              <strong>Email:</strong> legal@ghostcityalert.com
            </p>
          </section>

          <div className="bg-orange-500/10 border border-orange-500/30 rounded-lg p-4 mt-8">
            <p className="text-sm leading-relaxed">
              <strong className="text-orange-400">Important:</strong> GhostCity Alert is a community safety tool. Always prioritize your personal safety and trust your instincts. The platform provides data to inform decisions, not to replace personal judgment and caution.
            </p>
          </div>
        </div>
      </div>
      <Footer />
    </div>
  );
}

export default Terms;
