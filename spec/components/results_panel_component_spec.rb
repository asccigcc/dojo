require "rails_helper"

RSpec.describe ResultsPanelComponent, type: :component do
  let(:lesson) { create(:exercise, :lesson) }

  def render_for(**attributes)
    render_inline(described_class.new(submission: create(:submission, exercise: lesson, **attributes)))
  end

  it "shows both lesson checks and each practice issue with its explanation" do
    page = render_for(status: "failed", checks: { "behavior" => "passed", "practice" => "failed", "violations" => [ {} ] },
      failure_details: [ { "name" => "Practice · B006", "kind" => "practice", "message" => "Default to None.", "location" => "line 1" } ])

    expect(page.css("#check_behavior").text).to include("Passed", "Behavior preserved")
    expect(page.css("#check_practice").text).to include("Failed", "Practice applied", "(1 issue)")
    expect(page.text).to include("Practice · B006", "Default to None.", "line 1")
  end

  it "shows no check list for warm-ups and problems" do
    page = render_inline(described_class.new(submission: create(:submission, status: "passed")))

    expect(page.css("#check_behavior")).to be_empty
  end
end
