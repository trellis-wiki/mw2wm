"""Link rewriting when pages move into folders (--category-to-path)."""
from mw2wm.__main__ import _rewrite_links

INDEX = {"ada_fenwick": "lore/ada_fenwick", "main_page": "main_page",
         "old_guilds": "realm/old_guilds"}


def rewrite(text, folder="lore"):
    return _rewrite_links(text, {}, folder, INDEX)


def test_sibling_in_same_folder_stays_relative():
    assert rewrite("[[Ada Fenwick]]") == "[[Ada Fenwick]]"


def test_page_at_root_or_other_folder_gets_absolute_path():
    assert rewrite("[[Main Page]]") == "[Main Page](/main_page)"
    assert rewrite("[[Old Guilds]]") == "[Old Guilds](/realm/old_guilds)"


def test_missing_page_stays_relative_so_it_lands_in_this_folder():
    assert rewrite("[[Otto Brand]]") == "[[Otto Brand]]"
    assert rewrite("[the mayor](Otto_Brand)") == "[the mayor](Otto_Brand)"


def test_images_are_not_rewritten_as_links():
    src = "![A young man](Young_Man_In_Town.jpg){.thumb width=256}"
    assert rewrite(src) == src
