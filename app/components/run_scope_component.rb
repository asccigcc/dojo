# The "what does Run check" label next to the Run button. Broadcast with the
# parts, so it stays right when a pass unlocks the next part.
class RunScopeComponent < ApplicationComponent
  # @param page [ExercisePage]
  def initialize(page:)
    @page = page
  end

  def call
    tag.span(label, id: "run_scope", class: "text-xs text-slate-500", data: { stream_version: version })
  end

  private

  def label
    return t(".runs_part", number: @page.current_part) if @page.exercise.problem?

    @page.exercise.lesson? ? t(".runs_lesson") : t(".runs_warmup")
  end

  def version = @page.latest_submission&.stream_version || 0
end
