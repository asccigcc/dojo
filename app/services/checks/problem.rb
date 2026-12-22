module Checks
  # Problem check: the exercise's test file (minitest for Ruby, pytest for
  # Python) with PART=n, with the learner's code in place of the kit's work/ file.
  class Problem
    # @param exercise [Exercise] a problem
    # @param code [String]
    # @param part [Integer]
    def initialize(exercise, code, part:)
      @exercise = exercise
      @code = code
      @part = part
    end

    # @return [Hash]
    def payload
      { mode: language.test_mode, entry: @exercise.test_path, env: { "PART" => @part.to_s }, timeout_s: TIMEOUT_S, files: }
    end

    private

    def files
      { helper_path => @exercise.prelude_code, @exercise.test_path => @exercise.test_code, @exercise.code_path => @code }
    end

    def helper_path = File.join(File.dirname(@exercise.test_path), language.test_helper)

    def language = Language.fetch(@exercise.language)
  end
end
