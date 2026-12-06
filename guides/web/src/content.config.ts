/**
 * src/content.config.ts — Content collections.
 *
 * The academic chapter schema, extended with this curriculum's two extra parts:
 * `control` (Part II) and `convergence` (Part III). Since scaffold 5.x the package
 * exports `academicChapterSchema` and `academicParts`, so only `part` is overridden;
 * every other field — the 7-state `status`, `provenance`, `layout`, SEO fields —
 * comes from the package and tracks it on upgrade (audit 2026-12-05 F10 replaced a
 * hand-copied mirror that had already missed `layout`).
 *
 * The preset is explicit: scaffold 5.x has no fallback preset, and a missing `.env`
 * in CI must not select the wrong schema. The package's chapters *loader* is reused
 * by spreading the base collection; only the Zod `schema` is replaced.
 * Regression check: `make check` validates every chapter against this schema.
 */
import { academicChapterSchema, academicParts } from '@brandon_m_behring/book-scaffold-astro';
import { defineBookSchemas } from '@brandon_m_behring/book-scaffold-astro/schemas';
import { z } from 'astro/zod';

const base = defineBookSchemas({ preset: 'academic' });

const parts = [...academicParts, 'control', 'convergence'] as const;

const chapterSchema = academicChapterSchema.extend({ part: z.enum(parts) });

// The package types its collections as `Record<string, unknown>`; narrow before
// spreading, and fail at config load if the academic preset stops providing one.
const baseChapters = base.collections.chapters;
if (typeof baseChapters !== 'object' || baseChapters === null) {
  throw new Error(
    `content.config.ts: defineBookSchemas({ preset: 'academic' }) returned no ` +
      `"chapters" collection (got ${String(baseChapters)}); check the scaffold upgrade notes.`,
  );
}

export const collections = {
  ...base.collections,
  chapters: { ...baseChapters, schema: chapterSchema },
};
