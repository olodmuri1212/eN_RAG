import { useState } from 'react';

/** Generates a UUID v4 string. */
function uuid(): string {
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, (c) => {
    const r = (Math.random() * 16) | 0;
    const v = c === 'x' ? r : (r & 0x3) | 0x8;
    return v.toString(16);
  });
}

const SESSION_KEY = 'ec_widget_session_id';

/**
 * Returns a stable session ID scoped to the browser tab (sessionStorage).
 * A new ID is generated on each new tab/session.
 */
export function useSession(): string {
  const [sessionId] = useState<string>(() => {
    try {
      const existing = sessionStorage.getItem(SESSION_KEY);
      if (existing) return existing;
      const id = uuid();
      sessionStorage.setItem(SESSION_KEY, id);
      return id;
    } catch {
      // Private browsing or storage blocked — use ephemeral ID
      return uuid();
    }
  });

  return sessionId;
}
