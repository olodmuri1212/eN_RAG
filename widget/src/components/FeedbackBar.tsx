import React, { useState } from 'react';
import { postFeedback } from '../api/client';

interface Props {
  apiUrl: string;
  messageId: string;
}

export function FeedbackBar({ apiUrl, messageId }: Props): React.ReactElement {
  const [submitted, setSubmitted] = useState(false);

  async function handleVote(rating: 1 | -1): Promise<void> {
    if (submitted) return;
    setSubmitted(true);
    try {
      await postFeedback(apiUrl, { message_id: messageId, rating, comment: '' });
    } catch {
      // fire-and-forget — UI already shows thanks
    }
  }

  if (submitted) {
    return <div className="ec-feedback-thanks">Thanks for your feedback</div>;
  }

  return (
    <div className="ec-feedback-bar">
      <button
        className="ec-feedback-btn"
        onClick={() => void handleVote(1)}
        type="button"
        aria-label="Helpful"
        title="Helpful"
      >
        {/* Thumbs up SVG */}
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3H14z"/>
          <path d="M7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"/>
        </svg>
      </button>
      <button
        className="ec-feedback-btn"
        onClick={() => void handleVote(-1)}
        type="button"
        aria-label="Not helpful"
        title="Not helpful"
      >
        {/* Thumbs down SVG */}
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M10 15v4a3 3 0 0 0 3 3l4-9V2H5.72a2 2 0 0 0-2 1.7l-1.38 9a2 2 0 0 0 2 2.3H10z"/>
          <path d="M17 2h2.67A2.31 2.31 0 0 1 22 4v7a2.31 2.31 0 0 1-2.33 2H17"/>
        </svg>
      </button>
    </div>
  );
}
