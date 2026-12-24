return {
  ["book-commit"] = function(args, kwargs, meta)
    local root = quarto.project.directory
    -- A source archive may be unpacked inside an unrelated Git checkout.
    if not pandoc.List(pandoc.system.list_directory(root)):includes(".git") then
      return pandoc.Str("Unavailable")
    end

    local ok, result = pcall(pandoc.pipe, "git",
      {"-C", root, "rev-parse", "--verify", "HEAD"}, "")
    local sha = ok and result:match("^(%x+)%s*$")
    if not sha then return pandoc.Str("Unavailable") end

    local repo = pandoc.utils.stringify(meta.book["repo-url"])
    return pandoc.Link(pandoc.Code(sha:sub(1, 9)), repo .. "/commit/" .. sha)
  end
}
