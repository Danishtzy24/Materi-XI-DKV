import { COURSE } from './content';
import type { Chapter, LessonSection } from './types';

/* ---------- identitas bab ---------- */
export const SHORT_TITLES: Record<number, string> = {
  1: 'Pengenalan Fotografi',
  2: 'Teknik & Komposisi Fotografi',
  3: 'Figma',
  4: 'Motion Grafis',
  5: 'Desain Kemasan (Packaging)',
  6: 'Komik',};
export const BAB_ICONS: Record<number, string> = {
  1: 'camera', 2: 'compass', 3: 'globe',
  4: 'play', 5: 'map', 6: 'feather',};
const TONES = ['blue', 'teal', 'violet'] as const;
export type Tone = 'blue' | 'teal' | 'violet';
export const toneOf = (n: number): Tone => TONES[(n - 1) % TONES.length];
export const pad = (n: number) => String(n).padStart(2, '0');
export const babImg = (n: number) => `./assets/bab-${n}.jpg`;
export const shortTitleOf = (n: number) => SHORT_TITLES[n] ?? chapterById(n)?.title ?? '';

/** urutan 55 soal Latihan UAS mengikuti bank soal bab 1–6. */
export const UAS: string[] = [
  'F1-01', 'F1-02', 'F1-03', 'F1-04', 'F1-05', 'F1-06', 'F1-07', 'F1-08', 'F1-09', 'F1-10',
  'F2-01', 'F2-03', 'F2-04', 'F2-05', 'F2-15', 'F3-01', 'F3-02', 'F3-03', 'F4-01', 'F4-02',
  'F4-03', 'F5-01', 'F5-02', 'F5-03', 'F6-01', 'F6-02', 'F7-01', 'F7-02', 'F8-01', 'F8-02',
  'F9-01', 'F9-02', 'F9-03', 'F9-04', 'F9-05', 'F10-01', 'F10-02', 'F10-03', 'F10-04', 'F10-05',
  'KM-01', 'KM-02', 'KM-03', 'KM-04', 'KM-05', 'KM-06', 'KM-07', 'KM-08', 'KM-09', 'KM-10',
  'KM-11', 'KM-12', 'KM-13', 'KM-14', 'KM-15', 'UI-01', 'UI-02', 'UI-03', 'UI-04', 'UI-05',
  'UI-06', 'UI-07', 'UI-08', 'UI-09', 'UI-10',
];

export const chapters = COURSE.chapters;
export { COURSE };
export const chapterById = (n: number) => COURSE.chapters.find(c => c.id === n);
export const questionsOf = (n: number) => COURSE.questions.filter(q => q.group === n);
export const Q_MAP = new Map(COURSE.questions.map(q => [q.id, q]));
/** kelompok bab yang punya soal (untuk latihan campuran). */
export const QGROUPS = [...new Set(COURSE.questions.map(q => q.group))].sort((a, b) => a - b);

/* ---------- teks ---------- */
export const strip = (s: string) => String(s ?? '')
  .replace(/<[^>]+>/g, ' ')
  .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&(?:#39|apos);/g, "'")
  .replace(/\s+/g, ' ').trim();
export const plainIntro = (c: Chapter) => {
  const t = strip(c.intro) || (c.example ? `Contoh khas: ${strip(c.example)}` : strip(c.subtitle));
  return t.charAt(0).toUpperCase() + t.slice(1);
};

export const bodyOf = (s: LessonSection) => s.lead;
/** chips dari subtitel bab (pengertian · fungsi · area kerja · …). */
export const termsOf = (c: Chapter): string[] => c.subtitle.split(/[·,]/).map(t => t.trim()).filter(Boolean);
export const conceptOf = (_s: LessonSection): null => null;
/** paragraf pertama lead, untuk kartu ringkasan di peta bab. */
export function gistOf(s: LessonSection): string {
  const m = s.lead.match(/<p[^>]*>([\s\S]*?)<\/p>/i);
  let t = strip(m ? m[1] : s.lead);
  return t.length > 190 ? t.slice(0, 187).replace(/\s+\S*$/, '') + '…' : t;
}

/* ---------- cek pemahaman per bab ---------- */
/** 3 soal pertama tanpa bacaan panjang dipakai untuk cek pemahaman; latihan memakai semua. */
export const cekOf = (n: number) => questionsOf(n).filter(q => !q.text).slice(0, 3);

/* ---------- nomor & href ---------- */
export const secHref = (chId: number, secId: string) => `#/bab/${chId}/materi/${secId}`;
export const babHref = (n: number, tab: 'ringkas' | 'materi' | 'latihan' = 'ringkas') => tab === 'ringkas' ? `#/bab/${n}` : `#/bab/${n}/${tab}`;

export const COURSE_STATS = {
  bab: COURSE.counts.chapters,
  topik: COURSE.counts.sections,
  soal: COURSE.counts.questions,
};
