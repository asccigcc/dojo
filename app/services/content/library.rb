module Content
  # One language's content directory: content/<language>/{warmups,problems}.
  class Library
    attr_reader :language

    # @param dir [Pathname] e.g. content/python
    # @param language [Language::Definition]
    def initialize(dir, language)
      @dir = dir
      @language = language
    end

    # @return [Array<WarmupSource>]
    def warmup_sources
      @warmup_sources ||= @dir.glob("warmups/*/*.yml").sort.map { |path| WarmupSource.new(path, data_code, language) }
    end

    # @return [Array<ProblemSource>]
    def problem_sources
      @problem_sources ||= @dir.glob("problems/*/meta.yml").sort
        .map { |meta| ProblemSource.new(meta.dirname, test_helper, language) }
    end

    # @return [Array<LessonSource>] best-practice lessons, in curriculum order
    def lesson_sources
      @lesson_sources ||= @dir.glob("lessons/*/meta.yml").sort
        .map { |meta| LessonSource.new(meta.dirname, test_helper, language) }
    end

    # @return [Hash{Symbol=>Integer}]
    def counts = { problems: problem_sources.size, warmups: warmup_sources.size, lessons: lesson_sources.size }

    private

    def data_code = read_optional("warmups/#{language.file('data')}")

    def test_helper = read_optional("problems/#{language.test_helper}")

    def read_optional(path) = @dir.join(path).exist? ? @dir.join(path).read : ""
  end
end
