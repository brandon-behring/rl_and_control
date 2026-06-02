/**
 * src/content.config.ts — Content collections.
 *
 * Re-declares the academic `chapters` schema to extend the `part` enum with
 * `control` (Part II) and `convergence` (Part III). The package's
 * `academicChapterSchema` / `academicParts` are not exported, so we mirror the
 * academic chapter schema here (kept in sync with
 * @brandon_m_behring/book-scaffold-astro `dist/index.mjs` academicChapterSchema)
 * and reuse the package's chapters *loader* by spreading the base collection —
 * only the Zod `schema` is overridden. This is the spread + re-declare pattern the
 * scaffold documents. Regression check: `make check` must still validate every
 * existing `part: foundations` chapter (ch01–ch10).
 */
import { defineBookSchemas } from '@brandon_m_behring/book-scaffold-astro/schemas';
import { z } from 'astro:content';

const base = defineBookSchemas();

// The academic parts (foundations…synthesis) plus this curriculum's control/convergence.
const parts = [
  'foundations',
  'ssm-core',
  'beyond-ssm',
  'integration',
  'synthesis',
  'control',
  'convergence',
] as const;

const chapterStatus = [
  'implemented',
  'chapter_only',
  'reading_only',
  'prose_only',
  'code_only',
  'scaffolded',
  'planned',
] as const;

const citationBackstops = ['research-kb', 'manual', 'unverified'] as const;

const provenance = z
  .object({
    ai_tools: z.array(z.string()).default([]),
    prompts_archive: z.string().optional(),
    decisions_log: z.string().optional(),
    audit_history: z
      .array(z.object({ date: z.date(), type: z.string(), file: z.string() }))
      .default([]),
    citation_backstop: z.enum(citationBackstops).optional(),
  })
  .strict()
  .refine(
    (p) =>
      p.ai_tools.length > 0 ||
      p.audit_history.length > 0 ||
      Boolean(p.citation_backstop) ||
      Boolean(p.prompts_archive) ||
      Boolean(p.decisions_log),
    { message: 'provenance is present but empty — omit the key, or set at least one field' },
  )
  .optional();

// Mirror of academicChapterSchema, with `part` extended to the curriculum's parts.
const chapterSchema = z.object({
  week: z.number().int().min(1).max(99),
  part: z.enum(parts),
  title: z.string().min(1),
  slug: z.string().optional(),
  status: z.enum(chapterStatus),
  roadmap_lines: z.tuple([z.number().int(), z.number().int()]).optional(),
  code_path: z.string().optional(),
  tests_path: z.string().optional(),
  notebook_path: z.string().optional(),
  description: z.string().optional(),
  draft: z.boolean().default(false),
  author: z.string().optional(),
  published: z.date().optional(),
  updated: z.date().optional(),
  tags: z.array(z.string()).default([]),
  image: z.string().optional(),
  provenance,
});

export const collections = {
  ...base.collections,
  chapters: { ...base.collections.chapters, schema: chapterSchema },
};
