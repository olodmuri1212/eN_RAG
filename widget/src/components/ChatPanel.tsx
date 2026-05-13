import React, { useRef, useState, useCallback } from 'react';
import { MessageList } from './MessageList';
import { SuggestedQuestions } from './SuggestedQuestions';
import { Message } from '../hooks/useChat';

interface Props {
  messages: Message[];
  isLoading: boolean;
  error: string | null;
  apiUrl: string;
  widgetTitle: string;
  onSend: (text: string) => Promise<void>;
  onClose: () => void;
  onClearError: () => void;
}

const STARTER_QUESTIONS = [
  'How do I create a new VM?',
  'What hypervisors does eNlight 360\u00b0 support?',
  'How does auto-scaling work?',
];

export function ChatPanel({
  messages,
  isLoading,
  error,
  apiUrl,
  widgetTitle,
  onSend,
  onClose,
  onClearError,
}: Props): React.ReactElement {
  const [input, setInput] = useState('');
  const inputRef = useRef<HTMLTextAreaElement>(null);

  const handleSend = useCallback(async () => {
    const text = input.trim();
    if (!text || isLoading) return;
    setInput('');
    await onSend(text);
    inputRef.current?.focus();
  }, [input, isLoading, onSend]);

  const handleKeyDown = useCallback(
    (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        void handleSend();
      }
    },
    [handleSend],
  );

  const showStarters = messages.length === 0 && !isLoading;

  return (
    <div className="ec-panel" role="dialog" aria-label={widgetTitle}>
      {/* Header */}
      <div className="ec-panel-header">
        <div className="ec-panel-header-left">
          <div className="ec-panel-avatar" aria-hidden="true">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9V8h2v8zm4 0h-2V8h2v8z"/>
            </svg>
          </div>
          <span className="ec-panel-title">{widgetTitle}</span>
        </div>
        <button
          className="ec-panel-close"
          onClick={onClose}
          aria-label="Close assistant"
          type="button"
        >
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
            <line x1="18" y1="6" x2="6" y2="18"/>
            <line x1="6" y1="6" x2="18" y2="18"/>
          </svg>
        </button>
      </div>

      {/* Body */}
      <div className="ec-panel-body">
        {showStarters ? (
          <div className="ec-starters">
            <p className="ec-starters-hint">Ask me anything about EnlightCloud:</p>
            <SuggestedQuestions
              questions={STARTER_QUESTIONS}
              onSelect={(q) => void onSend(q)}
            />
          </div>
        ) : (
          <MessageList
            messages={messages}
            apiUrl={apiUrl}
            onSuggest={(q) => void onSend(q)}
          />
        )}
      </div>

      {/* Error banner */}
      {error && (
        <div className="ec-error-banner" role="alert">
          <span>{error}</span>
          <button onClick={onClearError} type="button" className="ec-error-dismiss">
            Retry
          </button>
        </div>
      )}

      {/* Input */}
      <div className="ec-input-row">
        <textarea
          ref={inputRef}
          className="ec-input"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Ask a question..."
          rows={1}
          disabled={isLoading}
          aria-label="Chat input"
        />
        <button
          className="ec-send-btn"
          onClick={() => void handleSend()}
          disabled={!input.trim() || isLoading}
          type="button"
          aria-label="Send message"
        >
          {isLoading ? (
            <span className="ec-spinner" aria-hidden="true" />
          ) : (
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <line x1="22" y1="2" x2="11" y2="13"/>
              <polygon points="22 2 15 22 11 13 2 9 22 2"/>
            </svg>
          )}
        </button>
      </div>
    </div>
  );
}
