# Today's language switch: one button per language, the current one marked.
class LanguageToggleComponent < ApplicationComponent
  # @param current [String] the language Today is showing
  def initialize(current:)
    @current = current
  end

  private

  attr_reader :current

  def classes(language)
    language.key == current ? "btn-primary" : "btn-secondary"
  end
end
