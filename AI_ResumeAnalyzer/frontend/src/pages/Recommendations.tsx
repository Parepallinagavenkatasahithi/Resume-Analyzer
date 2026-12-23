import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { Link } from 'react-router-dom';
import { Sparkles, AlertCircle } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export interface RecommendationCard {
  priority: 'High' | 'Medium' | 'Low';
  prob: string;
  why: string;
  fix: string;
}

export interface ResumeRecordForRecs {
  id: number;
  title: string;
  score: number;
  analysis_data?: {
    skills_found?: string[];
    detected_sections?: string[];
    quantified_metrics_count?: number;
    recommendations?: string[];
    top_jobs?: Array<{ title?: string; missing_skills?: string[] }>;
  } | null;
}

const API_BASE_URL =
  ((import.meta as unknown as { env?: Record<string, string> }).env?.VITE_API_URL ||
    'http://localhost:8000').replace(/\/+$/, '');

export function buildRecommendationsFromAnalysis(
  record: ResumeRecordForRecs | null
): RecommendationCard[] {
  if (!record) return [];
  const data = record.analysis_data || {};
  const cards: RecommendationCard[] = [];

  const skillsCount = data.skills_found?.length ?? 0;
  if (skillsCount < 5) {
    cards.push({
      priority: 'High',
      prob: 'Low technical keyword density detected.',
      why: 'ATS screeners rank resumes heavily on exact skill and tool matches.',
      fix: 'Add relevant languages, frameworks, and cloud tools from target job postings.',
    });
  }

  const metricsCount = data.quantified_metrics_count;
  if (metricsCount === undefined || metricsCount < 2) {
    cards.push({
      priority: 'High',
      prob: 'Missing quantifiable metrics in experience.',
      why: 'Recruiters want to see measurable impact, not just responsibilities.',
      fix: 'Add numbers, percentages, or dollar amounts to at least 3 bullet points.',
    });
  }

  if (data.detected_sections && !data.detected_sections.includes('Summary')) {
    cards.push({
      priority: 'Medium',
      prob: 'No summary section detected.',
      why: 'A concise summary establishes domain fit within seconds.',
      fix: 'Add a 2-3 sentence professional summary at the top of your resume.',
    });
  }

  const topMissing = data.top_jobs?.[0]?.missing_skills || [];
  if (topMissing.length > 0) {
    cards.push({
      priority: 'Medium',
      prob: `Missing key skills for ${data.top_jobs?.[0]?.title || 'top matched role'}.`,
      why: 'Bridging missing requirements boosts role compatibility scores.',
      fix: `Highlight hands-on experience with: ${topMissing.slice(0, 4).join(', ')}.`,
    });
  }

  if (cards.length === 0) {
    cards.push({
      priority: 'Low',
      prob: 'Strong baseline resume structure.',
      why: 'Your skills and sections cover core ATS expectations well.',
      fix: 'Fine-tune phrasing to mirror exact keywords for each role you apply to.',
    });
  }

  return cards;
}

export default function Recommendations() {
  const { token } = useAuth();
  const [latest, setLatest] = useState<ResumeRecordForRecs | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!token) {
      setLoading(false);
      return;
    }
    let cancelled = false;
    axios
      .get(`${API_BASE_URL}/api/history`, {
        headers: { Authorization: `Bearer ${token}` },
      })
      .then((res) => {
        if (!cancelled && Array.isArray(res.data) && res.data.length > 0) {
          setLatest(res.data[0]);
        }
      })
      .catch(() => {
        if (!cancelled) setError('Unable to load recommendations.');
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [token]);

  const recs = buildRecommendationsFromAnalysis(latest);

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-[#18181B] flex items-center gap-2">
          <Sparkles size={24} className="text-violet-600" /> Smart Recommendations
        </h2>
        <p className="text-[#71717A] mt-1">
          {latest
            ? `Actionable steps tailored to ${latest.title} (${latest.score}/100).`
            : "Actionable steps to improve your resume's performance."}
        </p>
      </div>

      {error && (
        <div
          role="alert"
          className="p-4 bg-red-50 border border-red-200 text-red-700 rounded-lg text-sm flex items-center gap-2"
        >
          <AlertCircle size={18} />
          <span>{error}</span>
        </div>
      )}

      {loading ? (
        <div className="bg-white p-12 rounded-xl border border-[#E4E4E7] text-center text-[#71717A]">
          Generating recommendations...
        </div>
      ) : !latest ? (
        <div className="bg-white p-12 rounded-xl border border-[#E4E4E7] text-center space-y-3">
          <p className="text-[#18181B] font-semibold">No resume analyzed yet</p>
          <p className="text-sm text-[#71717A]">
            Upload a resume to receive tailored ATS and skill-gap recommendations.
          </p>
          <Link
            to="/analyze"
            className="inline-block mt-2 px-4 py-2 bg-violet-600 hover:bg-violet-700 text-white text-sm font-medium rounded-lg"
          >
            Analyze Resume
          </Link>
        </div>
      ) : (
        <div className="space-y-4">
          {recs.map((r, i) => (
            <div key={i} className="bg-white p-6 rounded-xl border border-[#E4E4E7] shadow-sm">
              <div className="flex justify-between items-start mb-4">
                <h3 className="font-bold text-lg text-[#18181B] flex items-center gap-2">
                  <AlertCircle
                    size={18}
                    className={
                      r.priority === 'High'
                        ? 'text-red-500'
                        : r.priority === 'Medium'
                        ? 'text-orange-500'
                        : 'text-blue-500'
                    }
                  />
                  {r.prob}
                </h3>
                <span
                  className={`px-2.5 py-1 text-xs font-bold rounded-full border ${
                    r.priority === 'High'
                      ? 'bg-red-50 text-red-700 border-red-200'
                      : r.priority === 'Medium'
                      ? 'bg-orange-50 text-orange-700 border-orange-200'
                      : 'bg-gray-100 text-gray-700 border-gray-200'
                  }`}
                >
                  {r.priority} Priority
                </span>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="bg-[#F8F7FC] p-4 rounded-lg">
                  <h4 className="text-xs font-bold text-[#71717A] uppercase mb-1">
                    Why it matters
                  </h4>
                  <p className="text-sm text-[#3F3F46]">{r.why}</p>
                </div>
                <div className="bg-violet-50 p-4 rounded-lg border border-violet-100">
                  <h4 className="text-xs font-bold text-violet-700 uppercase mb-1">
                    Suggested Improvement
                  </h4>
                  <p className="text-sm text-[#18181B] font-medium">{r.fix}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
