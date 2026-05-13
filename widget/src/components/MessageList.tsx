import React, { useEffect, useRef } from 'react';
import { Message } from '../hooks/useChat';
import { DocCard } from './DocCard';
import { SuggestedQuestions } from './SuggestedQuestions';
import { FeedbackBar } from './FeedbackBar';

interface Props {
  messages: Message[];
  apiUrl: string;
  onSuggest: (q: string) => void;
}

/** Replace [1], [2] citation patterns with clickable superscripts. */
function renderWithCitations(text: string): React.ReactNode[] {
  const parts = text.split(/(\[\d+\])/g);
  return parts.map((part, i) => {
    const match = part.match(/^\[(\d+)\]$/);
    if (match) {
      const num = match[1];
      return (
        <sup
          key={i}
          className="ec-citation"
          onClick={() => {
            const card = document.querySelector(`.ec-doc-card:nth-child(${num})`);
            card?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
          }}
        >
          [{num}]
        </sup>
      );
    }
    return part;
  });
}

export function MessageList({ messages, apiUrl, onSuggest }: Props): React.ReactElement {
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  return (
    <div className="ec-message-list">
      {messages.map((msg) => (
        <div key={msg.id} className={`ec-message ec-message--${msg.role}`}>
          <div className="ec-message-bubble">
            {msg.role === 'assistant' && msg.isStreaming && msg.content === '' ? (
              <div className="ec-thinking">
                <span /><span /><span />
              </div>
            ) : (
              <>
                <span className="ec-message-content">
                  {renderWithCitations(msg.content)}
                </span>
                {msg.isStreaming && <span className="ec-cursor" aria-hidden="true" />}
              </>
            )}
          </div>

          {msg.role === 'assistant' && msg.cards && msg.cards.length > 0 && (
            <div className="ec-cards">
              {msg.cards.map((card, i) => (
                <DocCard key={card.url + i} card={card} index={i} />
              ))}
            </div>
          )}

          {msg.role === 'assistant' && msg.suggestions && msg.suggestions.length > 0 && (
            <SuggestedQuestions questions={msg.suggestions} onSelect={onSuggest} />
          )}

          {msg.role === 'assistant' && msg.isDone && msg.messageId && (
            <FeedbackBar apiUrl={apiUrl} messageId={msg.messageId} />
          )}
        </div>
      ))}
      <div ref={bottomRef} />
    </div>
  );
}
