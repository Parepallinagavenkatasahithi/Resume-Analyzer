export interface ExportableResumeRow {
  id: number;
  title: string;
  score: number;
  created_at: string;
}

const FORMULA_PREFIX_RE = /^[\s]*[=+\-@\t\r]/;

export function escapeCsvCell(value: string | number | null | undefined): string {
  const raw = value === null || value === undefined ? '' : String(value);
  const safe = FORMULA_PREFIX_RE.test(raw) ? `'${raw}` : raw;
  if (/[",\n\r]/.test(safe)) {
    return `"${safe.replace(/"/g, '""')}"`;
  }
  return safe;
}

export function buildHistoryCsv(rows: ExportableResumeRow[]): string {
  const header = ['ID', 'Title', 'ATS Score', 'Created At'].join(',');
  const lines = rows.map((row) =>
    [
      escapeCsvCell(row.id),
      escapeCsvCell(row.title),
      escapeCsvCell(row.score),
      escapeCsvCell(row.created_at),
    ].join(',')
  );
  return [header, ...lines].join('\n');
}
