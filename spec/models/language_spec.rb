require "rails_helper"

RSpec.describe Language do
  it "knows Ruby and Python, Ruby first" do
    expect(described_class.keys).to eq(%w[ruby python])
  end

  it "describes how each language is checked" do
    python = described_class.fetch("python")

    expect([ python.test_mode, python.test_helper, python.file("answer"), python.label ])
      .to eq([ "pytest", "dojo_helper.py", "answer.py", "Python" ])
  end

  it "has a runner configured for every language" do
    expect(Rails.application.config_for(:runners).keys.map(&:to_s)).to match_array(described_class.keys)
  end

  it "raises for unknown languages" do
    expect { described_class.fetch("cobol") }.to raise_error(KeyError)
  end
end
