# Hash keys keep insertion order and give O(1) membership; each version is a fresh array.
class VersionedSet
  def initialize
    @items = {}
    @history = [[]]
  end

  def add(item)
    return false if @items.key?(item)

    @items[item] = true
    record
  end

  def remove(item)
    return false unless @items.key?(item)

    @items.delete(item)
    record
  end

  def include?(item) = @items.key?(item)

  def version = @history.size - 1

  def list(at = nil)
    return @items.keys if at.nil?

    snapshot(at)&.dup
  end

  def revert_to(at)
    target = snapshot(at) or return nil
    @items = target.to_h { |item| [item, true] }
    record
    version
  end

  def diff(from, to)
    before = snapshot(from)
    after = snapshot(to)
    return nil unless before && after

    { added: after - before, removed: before - after }
  end

  private

  def record
    @history << @items.keys
    true
  end

  def snapshot(at) = at.between?(0, version) ? @history[at] : nil
end
