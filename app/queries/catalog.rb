# The full exercise list grouped by language, then kind, then category, with
# the learner's progress attached in a single extra query.
class Catalog
  KIND_ORDER = %w[warmup problem lesson].freeze

  Item = Data.define(:exercise, :progress)
  Section = Data.define(:language, :kind, :groups)

  # @param user [User]
  def initialize(user)
    @user = user
  end

  # @return [Array<String>] languages that have exercises, in display order
  def languages = sections.map(&:language).uniq

  # @return [Array<Section>] each with groups: { category => [Item] }
  def sections
    @sections ||= Language.keys.product(KIND_ORDER).filter_map do |language, kind|
      items = grouped[[ language, kind ]]
      Section.new(language, kind, items.group_by { |item| item.exercise.category }) if items
    end
  end

  private

  def grouped
    @grouped ||= items.group_by { |item| [ item.exercise.language, item.exercise.kind ] }
  end

  def items
    progress = @user.progresses.index_by(&:exercise_id)
    Exercise.in_catalog_order.map { |exercise| Item.new(exercise, progress[exercise.id]) }
  end
end
