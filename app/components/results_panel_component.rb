# The live results panel. Replaced over Turbo Streams as a run progresses.
class ResultsPanelComponent < ApplicationComponent
  # @param submission [Submission, nil] nil before the first run
  def initialize(submission:)
    @submission = submission
  end

  private

  attr_reader :submission

  def in_flight? = submission && !submission.finished?

  # pytest does not count assertions, so a zero count is left out.
  def counts
    key = submission.assertions.positive? ? ".counts" : ".counts_without_assertions"
    t(key, runs: submission.runs, assertions: submission.assertions,
      failures: submission.failures_count, errors: submission.errors_count, skips: submission.skips)
  end

  def failures = Array(submission&.failure_details)

  # Lessons report two checks: behavior (tests) and practice (rules).
  def checks = submission&.checks.presence || {}

  def violation_count = Array(checks["violations"]).size

  def practice?(failure) = failure["kind"] == "practice"

  def failure_classes(failure)
    practice?(failure) ? "border-amber-200 bg-amber-50 text-amber-900" : "border-rose-200 bg-rose-50 text-rose-900"
  end

  def invalid? = submission && !submission.persisted?

  def version = submission&.persisted? ? submission.stream_version : 0
end
