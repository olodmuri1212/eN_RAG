import React from 'react';
import { createRoot } from 'react-dom/client';
import { Widget } from './Widget';
import './styles/widget.css';

declare global {
  interface Window {
    __EC_CONFIG__?: { apiUrl?: string; primaryColor?: string; widgetTitle?: string };
  }
}

function mount(): void {
  let rootEl = document.getElementById('enlightcloud-widget-root');
  if (!rootEl) {
    rootEl = document.createElement('div');
    rootEl.id = 'enlightcloud-widget-root';
    document.body.appendChild(rootEl);
  }

  const cfg = window.__EC_CONFIG__ ?? {};
  const apiUrl = rootEl.getAttribute('data-api-url') ?? cfg.apiUrl ?? 'http://localhost:8001';
  const primaryColor = rootEl.getAttribute('data-primary-color') ?? cfg.primaryColor ?? '#0066CC';
  const widgetTitle = rootEl.getAttribute('data-widget-title') ?? cfg.widgetTitle ?? 'Ask EnlightCloud';

  createRoot(rootEl).render(
    <React.StrictMode>
      <Widget apiUrl={apiUrl} primaryColor={primaryColor} widgetTitle={widgetTitle} />
    </React.StrictMode>,
  );
}

// Mount immediately if DOM is ready, otherwise wait
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', mount);
} else {
  mount();
}
