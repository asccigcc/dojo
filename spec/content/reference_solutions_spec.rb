require "rails_helper"

# Proves every imported reference answer passes the check a learner's code
# would get, using the real runner harness for that exercise's language.
RSpec.describe "Imported content checks" do
  before(:all) { Content::Importer.new.call }
  after(:all) { Exercise.delete_all }

  def check(exercise, code, part: exercise.parts_count)
    LocalRunners.for(exercise.language).run(Checks.payload_for(exercise, code, part:))
  end

  Content::Importer.new.warmup_sources.each do |source|
    it "warm-up #{source.slug}: the reference answer passes" do
      result = check(Exercise.find_by!(slug: source.slug), source.attributes[:solution_code])

      expect(result.status).to eq("passed"), -> { result.failures.inspect + result.stderr }
    end
  end

  Content::Importer.new.problem_sources.each do |source|
    it "problem #{source.slug}: the reference solution passes every part cumulatively" do
      exercise = Exercise.find_by!(slug: source.slug)
      statuses = (1..exercise.parts_count).map { |part| check(exercise, exercise.solution_code, part:).status }

      expect(statuses).to all(eq("passed"))
    end

    it "problem #{source.slug}: the starter loads and fails part 1 (not a load error)" do
      exercise = Exercise.find_by!(slug: source.slug)
      result = check(exercise, exercise.starter_code, part: 1)

      expect(result.status).to eq("failed"), -> { result.stderr }
    end
  end

  Content::Importer.new.lesson_sources.each do |source|
    it "lesson #{source.slug}: the reference solution passes both checks" do
      result = check(Exercise.find_by!(slug: source.slug), source.attributes[:solution_code])

      expect([ result.status, result.checks["behavior"], result.checks["practice"] ]).to eq(%w[passed passed passed]),
        -> { result.failures.inspect }
    end

    it "lesson #{source.slug}: the starter fails the practice check#{' (and keeps the behavior)' if source.starter_passes_behavior?}" do
      result = check(Exercise.find_by!(slug: source.slug), source.attributes[:starter_code])

      expect(result.checks["practice"]).to eq("failed"), -> { result.failures.inspect }
      expect(result.checks["violations"]).not_to be_empty
      expect(result.checks["behavior"]).to eq("passed") if source.starter_passes_behavior?
    end
  end
end
