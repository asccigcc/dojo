module Checks
  # Lesson check, two parts run by the language's runner in one request:
  # behavior (the lesson's tests on the learner's code) and practice (the
  # lesson's ruff rules and AST checks on the same file).
  class Lesson
    # @param exercise [Exercise] a lesson
    # @param code [String]
    def initialize(exercise, code)
      @exercise = exercise
      @code = code
    end

    # @return [Hash]
    def payload
      { mode: "lesson", entry: @exercise.test_path, timeout_s: TIMEOUT_S, files:,
        practice: @exercise.practice_rules.merge("target" => @exercise.code_path) }
    end

    private

    def files
      { helper_path => @exercise.prelude_code, @exercise.test_path => @exercise.test_code, @exercise.code_path => @code }
    end

    def helper_path = File.join(File.dirname(@exercise.test_path), Language.fetch(@exercise.language).test_helper)
  end
end
