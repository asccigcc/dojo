module Content
  # One problem directory (content/<language>/problems/NN-slug/) mapped onto
  # Exercise attributes plus its parts.
  class ProblemSource
    # @param dir [Pathname] the problem directory
    # @param test_helper [String] shared test helper (PART gating)
    # @param language [Language::Definition]
    def initialize(dir, test_helper, language)
      @dir = dir
      @test_helper = test_helper
      @language = language
      @meta = YAML.safe_load_file(dir.join("meta.yml"))
      @markdown = ProblemMarkdown.new(read("problem.md"))
    end

    # @return [String]
    def slug = @meta.fetch("slug")

    # @return [Hash] attributes for Exercise#update!
    def attributes
      { kind: "problem", language: @language.key, category: @meta.fetch("category"), title: @meta.fetch("title"),
        position: @meta.fetch("position"), parts_count: parts.size, description_md: @markdown.intro,
        starter_code: read(@language.file("starter")), prelude_code: @test_helper, test_code: read(@language.file("test")),
        solution_code: read(@language.file("solution")), expected_code: nil, notes_md: @markdown.notes,
        code_path: @meta.fetch("code_path"), test_path: @meta.fetch("test_path") }
    end

    # @return [Hash{Integer=>String}] part number => markdown
    def parts = @markdown.parts

    private

    def read(name) = @dir.join(name).read
  end
end
