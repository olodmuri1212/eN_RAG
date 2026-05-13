import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import React from 'react';
import { Widget } from '../Widget';

// Mock useChat so we don't need a real backend
vi.mock('../hooks/useChat', () => ({
  useChat: () => ({
    messages: [],
    isLoading: false,
    error: null,
    sendMessage: vi.fn(),
    clearError: vi.fn(),
  }),
}));

vi.mock('../hooks/useSession', () => ({
  useSession: () => 'test-session-id',
}));

describe('Widget', () => {
  const defaultProps = {
    apiUrl: 'http://localhost:8001',
    primaryColor: '#0066CC',
    widgetTitle: 'Ask EnlightCloud',
  };

  it('renders the chat bubble when closed', () => {
    render(<Widget {...defaultProps} />);
    expect(screen.getByLabelText('Open EnlightCloud AI Assistant')).toBeInTheDocument();
  });

  it('opens the panel when bubble is clicked', () => {
    render(<Widget {...defaultProps} />);
    fireEvent.click(screen.getByLabelText('Open EnlightCloud AI Assistant'));
    expect(screen.getByRole('dialog')).toBeInTheDocument();
  });

  it('shows widget title in the panel header', () => {
    render(<Widget {...defaultProps} />);
    fireEvent.click(screen.getByLabelText('Open EnlightCloud AI Assistant'));
    expect(screen.getByText('Ask EnlightCloud')).toBeInTheDocument();
  });

  it('closes the panel when close button is clicked', () => {
    render(<Widget {...defaultProps} />);
    fireEvent.click(screen.getByLabelText('Open EnlightCloud AI Assistant'));
    fireEvent.click(screen.getByLabelText('Close assistant'));
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });

  it('shows starter questions when no messages', () => {
    render(<Widget {...defaultProps} />);
    fireEvent.click(screen.getByLabelText('Open EnlightCloud AI Assistant'));
    expect(screen.getByText('How do I create a new VM?')).toBeInTheDocument();
    expect(screen.getByText(/hypervisors/i)).toBeInTheDocument();
    expect(screen.getByText(/auto-scaling/i)).toBeInTheDocument();
  });
});
