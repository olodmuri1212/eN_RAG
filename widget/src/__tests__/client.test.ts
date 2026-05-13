import { describe, it, expect, vi, beforeEach } from 'vitest';
import { streamChat, postFeedback } from '../api/client';

function makeStream(lines: string[]): ReadableStream<Uint8Array> {
  const encoder = new TextEncoder();
  const body = lines.join('\n') + '\n';
  return new ReadableStream({
    start(controller) {
      controller.enqueue(encoder.encode(body));
      controller.close();
    },
  });
}

describe('streamChat', () => {
  beforeEach(() => {
    vi.restoreAllMocks();
  });

  it('yields token events', async () => {
    const lines = [
      'data: {"type":"token","content":"Hello"}',
      'data: {"type":"done","message_id":"abc"}',
    ];
    global.fetch = vi.fn().mockResolvedValue({
      ok: true,
      body: makeStream(lines),
    } as unknown as Response);

    const events = [];
    for await (const evt of streamChat('http://localhost:8001', 'sid', 'hi', [])) {
      events.push(evt);
    }
    expect(events[0]).toEqual({ type: 'token', content: 'Hello' });
    expect(events[1]).toEqual({ type: 'done', message_id: 'abc' });
  });

  it('yields error event on non-ok response', async () => {
    global.fetch = vi.fn().mockResolvedValue({
      ok: false,
      status: 500,
      body: null,
    } as unknown as Response);

    const events = [];
    for await (const evt of streamChat('http://localhost:8001', 'sid', 'hi', [])) {
      events.push(evt);
    }
    expect(events[0].type).toBe('error');
  });

  it('skips ping/comment lines', async () => {
    const lines = [
      ': ping',
      'data: {"type":"token","content":"A"}',
      'data: {"type":"done","message_id":"x"}',
    ];
    global.fetch = vi.fn().mockResolvedValue({
      ok: true,
      body: makeStream(lines),
    } as unknown as Response);

    const events = [];
    for await (const evt of streamChat('http://localhost:8001', 'sid', 'q', [])) {
      events.push(evt);
    }
    expect(events.length).toBe(2);
    expect(events[0].type).toBe('token');
  });

  it('stops after done event', async () => {
    const lines = [
      'data: {"type":"done","message_id":"x"}',
      'data: {"type":"token","content":"should not appear"}',
    ];
    global.fetch = vi.fn().mockResolvedValue({
      ok: true,
      body: makeStream(lines),
    } as unknown as Response);

    const events = [];
    for await (const evt of streamChat('http://localhost:8001', 'sid', 'q', [])) {
      events.push(evt);
    }
    expect(events.length).toBe(1);
    expect(events[0].type).toBe('done');
  });
});

describe('postFeedback', () => {
  it('POSTs to /feedback endpoint', async () => {
    const mockFetch = vi.fn().mockResolvedValue({ ok: true } as Response);
    global.fetch = mockFetch;
    await postFeedback('http://localhost:8001', {
      message_id: 'msg-1',
      rating: 1,
      comment: '',
    });
    expect(mockFetch).toHaveBeenCalledWith(
      'http://localhost:8001/feedback',
      expect.objectContaining({ method: 'POST' }),
    );
  });
});
