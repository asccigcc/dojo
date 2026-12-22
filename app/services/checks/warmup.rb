module Checks
  # Warm-up check: the value of the code's last expression, after the shared
  # data prelude, must `==` the rep's expected expression (same language).
  class Warmup
    # @param exercise [Exercise] a warm-up
    # @param code [String]
    def initialize(exercise, code)
      @exercise = exercise
      @code = code
    end

    # @return [Hash]
    def payload
      language = Language.fetch(@exercise.language)
      { mode: "expression", timeout_s: TIMEOUT_S,
        files: { language.file("prelude") => @exercise.prelude_code, language.file("answer") => @code,
                 language.file("expected") => @exercise.expected_code } }
    end
  end
end
