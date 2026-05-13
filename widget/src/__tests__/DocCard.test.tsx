import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import React from 'react';
import { DocCard } from '../components/DocCard';

const card = {
  title: 'VM Management',
  excerpt: 'Create and manage virtual machines in eNlight 360.',
  url: 'https://docs.enlightcloud.com/latest/Cloud/VM/',
  section: 'Cloud',
  score: 0.92,
};

describe('DocCard', () => {
  it('renders the card title', () => {
    render(<DocCard card={card} index={0} />);
    expect(screen.getByText('VM Management')).toBeInTheDocument();
  });

  it('renders the section pill', () => {
    render(<DocCard card={card} index={0} />);
    expect(screen.getByText('Cloud')).toBeInTheDocument();
  });

  it('renders the excerpt', () => {
    render(<DocCard card={card} index={0} />);
    expect(screen.getByText(/Create and manage/)).toBeInTheDocument();
  });

  it('has a link to the source URL', () => {
    render(<DocCard card={card} index={0} />);
    const link = screen.getByRole('link');
    expect(link).toHaveAttribute('href', card.url);
    expect(link).toHaveAttribute('target', '_blank');
  });

  it('sets animation delay based on index', () => {
    const { container } = render(<DocCard card={card} index={2} />);
    const el = container.firstChild as HTMLElement;
    expect(el.style.animationDelay).toBe('200ms');
  });
});
