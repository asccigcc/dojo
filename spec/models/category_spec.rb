require "rails_helper"

RSpec.describe Category do
  it "labels the same key differently per language" do
    expect(described_class.label("ruby", "sets")).to eq("Set F: sets")
    expect(described_class.label("python", "sets")).to eq("Set D: sets")
  end

  it "falls back to a humanized key" do
    expect(described_class.label("python", "brand-new")).to eq("Brand-new")
  end
end
