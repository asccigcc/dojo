# Display labels for exercise categories. Labels are per language because the
# same key means different things: Ruby's "sets" is warm-up Set F, Python's is
# its own set of reps.
module Category
  # @param language [String]
  # @param key [String]
  # @return [String]
  def self.label(language, key)
    I18n.t("categories.#{language}.#{key}", default: [ :"categories.#{key}", key.to_s.humanize ])
  end
end
