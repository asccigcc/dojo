module Content
  # Loads the versioned content files (content/<language>/) into the database.
  # Idempotent: upserts by slug, so it runs on every boot and from db:seed. It
  # never deletes an exercise, because that would delete the learner's
  # history with it.
  class Importer
    DEFAULT_ROOT = Rails.root.join("content")

    # @param root [Pathname] the directory holding one subdirectory per language
    def initialize(root: DEFAULT_ROOT)
      @root = root
    end

    # @return [Hash{String=>Hash}] per language: { problems: n, warmups: n }
    def call
      Exercise.transaction { (problem_sources + warmup_sources + lesson_sources).each { |source| upsert(source) } }
      libraries.to_h { |library| [ library.language.key, library.counts ] }
    end

    # @return [Array<Library>] languages that have a content directory
    def libraries
      @libraries ||= Language.all.filter_map do |language|
        Library.new(@root.join(language.key), language) if @root.join(language.key).directory?
      end
    end

    # @return [Array<WarmupSource>]
    def warmup_sources = libraries.flat_map(&:warmup_sources)

    # @return [Array<ProblemSource>]
    def problem_sources = libraries.flat_map(&:problem_sources)

    # @return [Array<LessonSource>]
    def lesson_sources = libraries.flat_map(&:lesson_sources)

    private

    def upsert(source)
      exercise = Exercise.find_or_initialize_by(slug: source.slug)
      exercise.update!(source.attributes)
      PartSync.new(exercise, source.parts).call
    end
  end
end
