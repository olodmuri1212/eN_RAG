import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import React from 'react';
import { FeedbackBar } from '../components/FeedbackBar';
import * as client from '../api/client';

describe('FeedbackBar', () => {
  it('renders thumbs up and down buttons', () => {
    render(<FeedbackBar apiUrl="http://localhost:8001" messageId="msg-1" />);
    expect(screen.getByLabelText('Helpful')).toBeInTheDocument();
    expect(screen.getByLabelText('Not helpful')).toBeInTheDocument();
  });

  it('shows thanks after thumbs up click', async () => {
    vi.spyOn(client, 'postFeedback').mockResolvedValue();
    render(<FeedbackBar apiUrl="http://localhost:8001" messageId="msg-1" />);
    fireEvent.click(screen.getByLabelText('Helpful'));
    await waitFor(() => {
      expect(screen.getByText(/thanks for your feedback/i)).toBeInTheDocument();
    });
  });

  it('shows thanks after thumbs down click', async () => {
    vi.spyOn(client, 'postFeedback').mockResolvedValue();
    render(<FeedbackBar apiUrl="http://localhost:8001" messageId="msg-1" />);
    fireEvent.click(screen.getByLabelText('Not helpful'));
    await waitFor(() => {
      expect(screen.getByText(/thanks for your feedback/i)).toBeInTheDocument();
    });
  });

  it('does not submit twice', async () => {
    const spy = vi.spyOn(client, 'postFeedback').mockResolvedValue();
    render(<FeedbackBar apiUrl="http://localhost:8001" messageId="msg-1" />);
    fireEvent.click(screen.getByLabelText('Helpful'));
    await waitFor(() => screen.getByText(/thanks/i));
    // Buttons are gone — no second click possible
    expect(screen.queryByLabelText('Helpful')).not.toBeInTheDocument();
    expect(spy).toHaveBeenCalledTimes(1);
  });
});
