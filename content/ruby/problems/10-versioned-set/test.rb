require_relative "test_helper"
load_target "10_versioned_set"

class VersionedSetTest < Minitest::Test
  def setup
    @s = VersionedSet.new
  end

  def build_history
    @s.add("a")      # v1 [a]
    @s.add("b")      # v2 [a, b]
    @s.add("a")      # no-op
    @s.remove("a")   # v3 [b]
  end

  def test_part1_add_remove_include
    assert @s.add("a")
    refute @s.add("a")
    assert @s.include?("a")
    assert @s.remove("a")
    refute @s.remove("a")
    refute @s.include?("a")
    assert_equal [], @s.list
  end

  def test_part1_insertion_order_and_readd
    %w[c a b].each { |x| @s.add(x) }
    @s.remove("c")
    @s.add("c")
    assert_equal %w[a b c], @s.list
  end

  def test_part1_nil_and_false_items
    assert @s.add(nil)
    assert @s.add(false)
    assert @s.include?(false)
    refute @s.add(false)
    assert_equal [nil, false], @s.list
  end

  def test_part1_list_returns_a_copy
    @s.add("a")
    @s.list << "hacked"
    assert_equal ["a"], @s.list
  end

  def test_part2_versions
    part 2
    assert_equal 0, @s.version
    assert_equal [], @s.list(0)
    build_history
    assert_equal 3, @s.version
    assert_equal ["a"], @s.list(1)
    assert_equal %w[a b], @s.list(2)
    assert_equal ["b"], @s.list(3)
    assert_equal ["b"], @s.list
    assert_nil @s.list(99)
    assert_nil @s.list(-1)
  end

  def test_part2_history_never_changes
    part 2
    build_history
    @s.add("z")
    @s.list(2) << "hacked"
    assert_equal %w[a b], @s.list(2)
    assert_equal ["a"], @s.list(1)
    assert_equal 4, @s.version
  end

  def test_part3_revert_to
    part 3
    build_history
    assert_equal 4, @s.revert_to(2)
    assert_equal %w[a b], @s.list
    assert_equal ["b"], @s.list(3)
    assert @s.include?("a")
    refute @s.add("b")
    assert @s.add("c")
    assert_equal 5, @s.version
    assert_nil @s.revert_to(42)
    assert_equal 5, @s.version
  end

  def test_part4_diff
    part 4
    build_history
    @s.add("c")   # v4 [b, c]
    assert_equal({ added: ["b"], removed: ["a"] }, @s.diff(1, 3))
    assert_equal({ added: %w[b c], removed: [] }, @s.diff(0, 4))
    assert_equal({ added: [], removed: %w[a b] }, @s.diff(2, 0))
    assert_equal({ added: [], removed: [] }, @s.diff(3, 3))
    assert_nil @s.diff(1, 99)
  end
end
