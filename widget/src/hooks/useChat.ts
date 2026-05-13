import { useCallback, useReducer, useRef } from 'react';
import { streamChat, DocCard } from '../api/client';

export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  isStreaming: boolean;
  isDone: boolean;
  cards?: DocCard[];
  suggestions?: string[];
  messageId?: string; // from done event, used for feedback
}

interface ChatState {
  messages: Message[];
  isLoading: boolean;
  error: string | null;
}

type Action =
  | { type: 'USER_MESSAGE'; payload: Message }
  | { type: 'ASSISTANT_START'; payload: Message }
  | { type: 'APPEND_TOKEN'; id: string; content: string }
  | { type: 'SET_CARDS'; id: string; cards: DocCard[] }
  | { type: 'SET_SUGGESTIONS'; id: string; questions: string[] }
  | { type: 'SET_DONE'; id: string; messageId: string }
  | { type: 'SET_ERROR'; error: string }
  | { type: 'CLEAR_ERROR' };

const MAX_VISIBLE = 10;

function reducer(state: ChatState, action: Action): ChatState {
  switch (action.type) {
    case 'USER_MESSAGE': {
      const msgs = [...state.messages, action.payload];
      return {
        ...state,
        messages: msgs.slice(-MAX_VISIBLE),
        isLoading: true,
        error: null,
      };
    }
    case 'ASSISTANT_START': {
      const msgs = [...state.messages, action.payload];
      return { ...state, messages: msgs.slice(-MAX_VISIBLE) };
    }
    case 'APPEND_TOKEN':
      return {
        ...state,
        messages: state.messages.map((m) =>
          m.id === action.id ? { ...m, content: m.content + action.content } : m,
        ),
      };
    case 'SET_CARDS':
      return {
        ...state,
        messages: state.messages.map((m) =>
          m.id === action.id ? { ...m, cards: action.cards } : m,
        ),
      };
    case 'SET_SUGGESTIONS':
      return {
        ...state,
        messages: state.messages.map((m) =>
          m.id === action.id ? { ...m, suggestions: action.questions } : m,
        ),
      };
    case 'SET_DONE':
      return {
        ...state,
        isLoading: false,
        messages: state.messages.map((m) =>
          m.id === action.id
            ? { ...m, isStreaming: false, isDone: true, messageId: action.messageId }
            : m,
        ),
      };
    case 'SET_ERROR':
      return {
        ...state,
        isLoading: false,
        error: action.error,
        messages: state.messages.map((m) =>
          m.isStreaming ? { ...m, isStreaming: false, isDone: true } : m,
        ),
      };
    case 'CLEAR_ERROR':
      return { ...state, error: null };
    default:
      return state;
  }
}

let msgCounter = 0;
function newId(): string {
  return `msg-${++msgCounter}-${Date.now()}`;
}

export interface UseChatReturn {
  messages: Message[];
  isLoading: boolean;
  error: string | null;
  sendMessage: (text: string) => Promise<void>;
  clearError: () => void;
}

export function useChat(apiUrl: string, sessionId: string): UseChatReturn {
  const [state, dispatch] = useReducer(reducer, {
    messages: [],
    isLoading: false,
    error: null,
  });

  // Keep a ref to messages so the async generator can read latest history
  const messagesRef = useRef<Message[]>(state.messages);
  messagesRef.current = state.messages;

  const sendMessage = useCallback(
    async (text: string) => {
      const userMsg: Message = {
        id: newId(),
        role: 'user',
        content: text,
        isStreaming: false,
        isDone: true,
      };
      dispatch({ type: 'USER_MESSAGE', payload: userMsg });

      const assistantId = newId();
      const assistantMsg: Message = {
        id: assistantId,
        role: 'assistant',
        content: '',
        isStreaming: true,
        isDone: false,
      };
      dispatch({ type: 'ASSISTANT_START', payload: assistantMsg });

      // Build history from messages prior to this turn (exclude current user msg)
      const history = messagesRef.current
        .filter((m) => m.isDone)
        .map((m) => ({ role: m.role, content: m.content }));

      try {
        for await (const evt of streamChat(apiUrl, sessionId, text, history)) {
          switch (evt.type) {
            case 'token':
              dispatch({ type: 'APPEND_TOKEN', id: assistantId, content: evt.content });
              break;
            case 'cards':
              dispatch({ type: 'SET_CARDS', id: assistantId, cards: evt.cards });
              break;
            case 'suggestions':
              dispatch({ type: 'SET_SUGGESTIONS', id: assistantId, questions: evt.questions });
              break;
            case 'done':
              dispatch({ type: 'SET_DONE', id: assistantId, messageId: evt.message_id });
              break;
            case 'error':
              dispatch({ type: 'SET_ERROR', error: evt.message });
              break;
          }
        }
      } catch (err) {
        dispatch({
          type: 'SET_ERROR',
          error: err instanceof Error ? err.message : 'Connection failed',
        });
      }
    },
    [apiUrl, sessionId],
  );

  return {
    messages: state.messages,
    isLoading: state.isLoading,
    error: state.error,
    sendMessage,
    clearError: () => dispatch({ type: 'CLEAR_ERROR' }),
  };
}
