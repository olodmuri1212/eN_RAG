import React from 'react';

interface Props {
  questions: string[];
  onSelect: (q: string) => void;
}

export function SuggestedQuestions({ questions, onSelect }: Props): React.ReactElement {
  return (
    <div className="ec-suggestions">
      {questions.map((q) => (
        <button
          key={q}
          className="ec-suggestion-chip"
          onClick={() => onSelect(q)}
          type="button"
        >
          {q}
        </button>
      ))}
    </div>
  );
}
