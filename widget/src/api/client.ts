/** Typed API client for the EnlightCloud RAG backend. */

export interface HistoryMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface DocCard {
  title: string;
  excerpt: string;
  url: string;
  section: string;
  score: number;
}

export type SSEEvent =
  | { type: 'token'; content: string }
  | { type: 'cards'; cards: DocCard[] }
  | { type: 'suggestions'; questions: string[] }
  | { type: 'done'; message_id: string }
  | { type: 'error'; message: string };

export interface SearchResponse {
  cards: DocCard[];
}

export interface FeedbackPayload {
  message_id: string;
  rating: 1 | -1;
  comment: string;
}

/**
 * Stream /chat via fetch + ReadableStream, yielding parsed SSE events.
 * Caller is responsible for breaking the loop on 'done' or 'error'.
 */
export async function* streamChat(
  apiUrl: string,
  sessionId: string,
  message: string,
  history: HistoryMessage[],
): AsyncGenerator<SSEEvent> {
  const res = await fetch(`${apiUrl}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ session_id: sessionId, message, history }),
  });

  if (!res.ok || !res.body) {
    yield { type: 'error', message: `HTTP ${res.status}` };
    return;
  }

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buf = '';

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buf += decoder.decode(value, { stream: true });
    const lines = buf.split('\n');
    buf = lines.pop() ?? '';

    for (const line of lines) {
      if (!line.startsWith('data: ')) continue;
      const raw = line.slice(6).trim();
      if (!raw) continue;
      try {
        const evt = JSON.parse(raw) as SSEEvent;
        yield evt;
        if (evt.type === 'done' || evt.type === 'error') return;
      } catch {
        // malformed line — skip
      }
    }
  }
}

/** POST /feedback */
export async function postFeedback(
  apiUrl: string,
  payload: FeedbackPayload,
): Promise<void> {
  await fetch(`${apiUrl}/feedback`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
}
