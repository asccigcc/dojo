FactoryBot.define do
  factory :exercise do
    sequence(:slug) { |n| "warmup-x#{n}" }
    sequence(:position) { |n| n }
    kind { "warmup" }
    language { "ruby" }
    category { "hashes" }
    title { "Count words" }
    description_md { "Count each word in `WORDS`." }
    prelude_code { "WORDS = %w[a b a].freeze" }
    solution_code { "WORDS.tally" }
    expected_code { '{ "a" => 2, "b" => 1 }' }

    trait :python do
      sequence(:slug) { |n| "python-x#{n}" }
      language { "python" }
      prelude_code { "WORDS = ['a', 'b', 'a']" }
      solution_code { "from collections import Counter\nCounter(WORDS)" }
      expected_code { "{'a': 2, 'b': 1}" }
    end

    # Use with :problem.
    trait :python_problem do
      sequence(:slug) { |n| "python-problem-#{n}" }
      language { "python" }
      prelude_code { "import pytest\n" }
      starter_code { "class Counter:\n    pass\n" }
      test_code { "from dojo_helper import part\n" }
      solution_code { "class Counter:\n    value = 0\n" }
      code_path { "work/counter.py" }
      test_path { "tests/test_counter.py" }
    end

    trait :lesson do
      sequence(:slug) { |n| "python-lesson-#{n}" }
      kind { "lesson" }
      language { "python" }
      category { "design" }
      sequence(:title) { |n| format("%02d · No mutable defaults", n) }
      prelude_code { "import pytest\n" }
      starter_code { "def add(item, items=[]):\n    items.append(item)\n    return items\n" }
      test_code { "from practice import add\n" }
      solution_code { "def add(item, items=None):\n    return [*(items or []), item]\n" }
      expected_code { nil }
      code_path { "work/practice.py" }
      test_path { "tests/test_lesson.py" }
      description_md { "**The practice.** Default to `None`.\n\n**Source.** PEP 8" }
      practice_rules { { "ruff" => [ "B006" ], "ast" => [], "explain" => { "B006" => "Default to None." } } }
    end

    trait :problem do
      sequence(:slug) { |n| "problem-#{n}" }
      kind { "problem" }
      category { "intervals" }
      title { "Counter" }
      parts_count { 2 }
      prelude_code { "require \"minitest/autorun\"" }
      starter_code { "class Counter\nend\n" }
      test_code { "require_relative \"test_helper\"\n" }
      solution_code { "class Counter\nend\n" }
      expected_code { nil }
      code_path { "work/counter.rb" }
      test_path { "tests/counter_test.rb" }
      notes_md { "Ask about edge cases." }

      after(:create) do |exercise|
        (1..exercise.parts_count).each do |number|
          exercise.parts.create!(number:, description_md: "Part #{number} text")
        end
      end
    end
  end
end
