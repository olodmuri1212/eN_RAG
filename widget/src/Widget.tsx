import React, { useState, useEffect } from 'react';
import { ChatPanel } from './components/ChatPanel';
import { useChat } from './hooks/useChat';
import { useSession } from './hooks/useSession';

interface Props {
  apiUrl: string;
  primaryColor: string;
  widgetTitle: string;
}

export function Widget({ apiUrl, primaryColor, widgetTitle }: Props): React.ReactElement {
  const [isOpen, setIsOpen] = useState(false);
  const sessionId = useSession();
  const { messages, isLoading, error, sendMessage, clearError } = useChat(apiUrl, sessionId);

  // Inject CSS custom properties derived from primaryColor
  useEffect(() => {
    const root = document.getElementById('enlightcloud-widget-root');
    if (!root) return;
    // Derive a lighter shade by blending with white (~20% darker base)
    root.style.setProperty('--ec-primary', primaryColor);
    root.style.setProperty('--ec-primary-light', lighten(primaryColor));
  }, [primaryColor]);

  return (
    <>
      {/* Floating bubble */}
      {!isOpen && (
        <button
          className="ec-bubble"
          onClick={() => setIsOpen(true)}
          aria-label="Open EnlightCloud AI Assistant"
          type="button"
        >
          <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
            <path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm-2 12H6v-2h12v2zm0-3H6V9h12v2zm0-3H6V6h12v2z"/>
          </svg>
        </button>
      )}

      {/* Chat panel */}
      {isOpen && (
        <ChatPanel
          messages={messages}
          isLoading={isLoading}
          error={error}
          apiUrl={apiUrl}
          widgetTitle={widgetTitle}
          onSend={sendMessage}
          onClose={() => setIsOpen(false)}
          onClearError={clearError}
        />
      )}
    </>
  );
}

/** Lighten a hex colour by mixing with white at 20%. */
function lighten(hex: string): string {
  const r = parseInt(hex.slice(1, 3), 16);
  const g = parseInt(hex.slice(3, 5), 16);
  const b = parseInt(hex.slice(5, 7), 16);
  const mix = (c: number) => Math.round(c + (255 - c) * 0.2);
  return `#${mix(r).toString(16).padStart(2, '0')}${mix(g).toString(16).padStart(2, '0')}${mix(b).toString(16).padStart(2, '0')}`;
}
