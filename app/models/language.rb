# The practice languages Dojo knows. Each one has its own content directory
# (content/<key>/), its own runner container (config/runners.yml), and a
# test mode its runner understands. Adding a language starts here.
class Language
  Definition = Data.define(:key, :extension, :test_mode, :test_helper) do
    # @return [String] display name, e.g. "Python"
    def label = I18n.t("languages.#{key}")

    # @param basename [String]
    # @return [String] e.g. "answer.py"
    def file(basename) = "#{basename}.#{extension}"
  end

  ALL = {
    "ruby" => Definition.new(key: "ruby", extension: "rb", test_mode: "minitest", test_helper: "test_helper.rb"),
    "python" => Definition.new(key: "python", extension: "py", test_mode: "pytest", test_helper: "dojo_helper.py")
  }.freeze
  DEFAULT = "ruby"

  # @param key [String, Symbol]
  # @return [Definition]
  # @raise [KeyError] for an unknown language
  def self.fetch(key) = ALL.fetch(key.to_s)

  # @return [Array<String>] in display order
  def self.keys = ALL.keys

  # @return [Array<Definition>] in display order
  def self.all = ALL.values
end
