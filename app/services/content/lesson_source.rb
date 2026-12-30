module Content
  # One best-practice lesson (content/<language>/lessons/NN-slug/) mapped onto
  # Exercise attributes. A lesson has one step: refactor the starter (working
  # but unidiomatic code) so the behavior tests still pass and the practice
  # rules (ruff codes + AST checks in meta.yml) pass too.
  class LessonSource
    CODE_PATH = "work/practice.py".freeze
    TEST_PATH = "tests/test_lesson.py".freeze

    # @param dir [Pathname] the lesson directory
    # @param test_helper [String] shared test helper
    # @param language [Language::Definition]
    def initialize(dir, test_helper, language)
      @dir = dir
      @test_helper = test_helper
      @language = language
      @meta = YAML.safe_load_file(dir.join("meta.yml"))
    end

    # @return [String]
    def slug = @meta.fetch("slug")

    # @return [Hash] attributes for Exercise#update!
    def attributes
      { kind: "lesson", language: @language.key, category: @meta.fetch("category"), title: @meta.fetch("title"),
        position: @meta.fetch("position"), parts_count: 1, description_md: read("lesson.md"),
        starter_code: read(@language.file("starter")), prelude_code: @test_helper, test_code: read(@language.file("test")),
        solution_code: read(@language.file("solution")), expected_code: nil, notes_md: @meta["notes"],
        code_path: CODE_PATH, test_path: TEST_PATH, practice_rules: @meta.fetch("practice") }
    end

    # @return [Hash] lessons have no parts
    def parts = {}

    # @return [Boolean] false for lessons where the starter cannot keep the
    #   behavior (none today); the content spec uses it
    def starter_passes_behavior? = @meta.fetch("starter_passes_behavior", true)

    private

    def read(name) = @dir.join(name).read
  end
end
