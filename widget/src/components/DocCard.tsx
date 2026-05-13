import React from 'react';
import { DocCard as DocCardType } from '../api/client';

interface Props {
  card: DocCardType;
  index: number;
}

function stripMarkdown(text: string): string {
  return text
    .replace(/^#{1,6}\s+/gm, '')
    .replace(/\*{1,3}([^*]+)\*{1,3}/g, '$1')
    .replace(/_{1,3}([^_]+)_{1,3}/g, '$1')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/^\s*[-*+]\s+/gm, '')
    .replace(/^\s*\d+\\?\.\s*/gm, '')
    .replace(/\n{2,}/g, ' ')
    .trim();
}

export function DocCard({ card, index }: Props): React.ReactElement {
  return (
    <a
      href={card.url}
      target="_blank"
      rel="noopener noreferrer"
      className="ec-doc-card"
      style={{ animationDelay: `${index * 100}ms` }}
    >
      <div className="ec-doc-card-section">{card.section}</div>
      <div className="ec-doc-card-title">{card.title}</div>
      <div className="ec-doc-card-excerpt">{stripMarkdown(card.excerpt)}</div>
      <div className="ec-doc-card-link">
        Read more
        <svg width="12" height="12" viewBox="0 0 12 12" fill="none" aria-hidden="true">
          <path d="M2.5 6h7M6.5 3l3 3-3 3" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"/>
        </svg>
      </div>
    </a>
  );
}
