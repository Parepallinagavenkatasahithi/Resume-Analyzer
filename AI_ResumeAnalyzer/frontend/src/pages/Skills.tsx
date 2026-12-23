import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { Link } from 'react-router-dom';
import { BrainCircuit, Star, AlertTriangle, AlertCircle } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export interface SkillAnalysisRecord {
  id: number;
  title: string;
  analysis_data?: {
    skills_found?: string[];
    extracted_text_preview?: string;
    raw_text?: string;
    top_jobs?: Array<{ missing_skills?: string[] }>;
  } | null;
}

const SOFT_SKILL_KEYWORDS = [
  'Leadership',
  'Communication',
  'Agile',
  'Problem Solving',
  'Collaboration',
  'Mentoring',
  'Project Management',
];

const API_BASE_URL =
  ((import.meta as unknown as { env?: Record<string, string> }).env?.VITE_API_URL ||
    'http://localhost:8000').replace(/\/+$/, '');

export function deriveSkillBreakdown(records: SkillAnalysisRecord[]) {
  if (records.length === 0) {
    return {
      resumeTitle: null as string | null,
      technical: [] as string[],
      soft: [] as string[],
      missing: [] as string[],
    };
  }

  const latest = records[0];
  const data = latest.analysis_data || {};
  const technical = Array.from(new Set(data.skills_found || []));
  const techLower = new Set(technical.map((s) => s.toLowerCase()));

  const textBlob = `${data.raw_text || ''} ${data.extracted_text_preview || ''}`.toLowerCase();
  const soft = SOFT_SKILL_KEYWORDS.filter((kw) => textBlob.includes(kw.toLowerCase()));

  const missingSet = new Set<string>();
  for (const job of data.top_jobs || []) {
    for (const req of job.missing_skills || []) {
      if (!techLower.has(req.toLowerCase())) {
        missingSet.add(req);
      }
    }
  }

  return {
    resumeTitle: latest.title,
    technical,
    soft,
    missing: Array.from(missingSet),
  };
}

export default function Skills() {
  const { token } = useAuth();
  const [records, setRecords] = useState<SkillAnalysisRecord[]>([]);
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
        if (!cancelled) setRecords(Array.isArray(res.data) ? res.data : []);
      })
      .catch(() => {
        if (!cancelled) setError('Unable to load skills analysis.');
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [token]);

  const breakdown = deriveSkillBreakdown(records);

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-[#18181B]">Skills Analysis</h2>
        <p className="text-[#71717A] mt-1">
          {breakdown.resumeTitle
            ? `Skills extracted from your latest resume: ${breakdown.resumeTitle}`
            : 'Detailed breakdown of skills extracted from your latest resume.'}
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
          Loading skills breakdown...
        </div>
      ) : records.length === 0 ? (
        <div className="bg-white p-12 rounded-xl border border-[#E4E4E7] text-center space-y-3">
          <p className="text-[#18181B] font-semibold">No resume analyzed yet</p>
          <p className="text-sm text-[#71717A]">
            Upload a resume to inspect detected technical skills and role gaps.
          </p>
          <Link
            to="/analyze"
            className="inline-block mt-2 px-4 py-2 bg-violet-600 hover:bg-violet-700 text-white text-sm font-medium rounded-lg"
          >
            Analyze Resume
          </Link>
        </div>
      ) : (
        <>
          <div className="bg-white p-6 rounded-xl border border-[#E4E4E7] shadow-sm">
            <h3 className="font-bold text-lg mb-4 flex items-center gap-2 text-[#18181B]">
              <BrainCircuit size={20} className="text-violet-600" /> Detected Technical Skills
            </h3>
            <div className="flex flex-wrap gap-2">
              {breakdown.technical.length > 0 ? (
                breakdown.technical.map((s) => (
                  <span
                    key={s}
                    className="px-3 py-1.5 bg-[#F8F7FC] border border-[#E4E4E7] text-[#18181B] rounded-lg text-sm font-medium"
                  >
                    {s}
                  </span>
                ))
              ) : (
                <span className="text-sm text-[#71717A] italic">
                  No technical skills detected in the latest resume.
                </span>
              )}
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-white p-6 rounded-xl border border-[#E4E4E7] shadow-sm">
              <h3 className="font-bold text-lg mb-4 flex items-center gap-2 text-[#18181B]">
                <Star size={20} className="text-yellow-500" /> Detected Soft Skills
              </h3>
              <div className="flex flex-wrap gap-2">
                {breakdown.soft.length > 0 ? (
                  breakdown.soft.map((s) => (
                    <span
                      key={s}
                      className="px-3 py-1.5 bg-yellow-50 border border-yellow-200 text-yellow-800 rounded-lg text-sm font-medium"
                    >
                      {s}
                    </span>
                  ))
                ) : (
                  <span className="text-sm text-[#71717A] italic">
                    Consider highlighting leadership, communication, or agile collaboration.
                  </span>
                )}
              </div>
            </div>

            <div className="bg-white p-6 rounded-xl border border-[#E4E4E7] shadow-sm">
              <h3 className="font-bold text-lg mb-4 flex items-center gap-2 text-[#18181B]">
                <AlertTriangle size={20} className="text-orange-500" /> Recommended Role Skills
              </h3>
              <p className="text-sm text-[#71717A] mb-4">
                Missing skills across your top matched job roles.
              </p>
              <div className="flex flex-wrap gap-2">
                {breakdown.missing.length > 0 ? (
                  breakdown.missing.map((s) => (
                    <span
                      key={s}
                      className="px-3 py-1.5 bg-orange-50 border border-orange-200 text-orange-800 rounded-lg text-sm font-medium"
                    >
                      {s}
                    </span>
                  ))
                ) : (
                  <span className="text-sm text-green-700 font-medium">
                    Great coverage for your top matched roles.
                  </span>
                )}
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
