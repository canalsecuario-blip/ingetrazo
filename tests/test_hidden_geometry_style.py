# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Marco Sumari Tellez and IngeTrazo contributors.
"""The built-in Hidden Geometry style shows the hidden faces and edges.

Picked from Camera ▸ Style, it turns on the scene's Hidden Geometry switch
(the see-through grid that lets hidden geometry be selected and unhidden),
and the Camera menu's checkmark follows.
"""
from __future__ import annotations

import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

if QApplication.instance() is None:
    QApplication(sys.argv[:1])

from core.style import BUILTIN_STYLES, Style, style_by_name


def _window():
    from views.main_window import MainWindow
    return MainWindow()


def _close(win):
    win._saved_version = win.viewport.scene.version
    win.close()


def test_preset_remembers_hidden_geometry_on():
    preset = next(p for p in BUILTIN_STYLES if p.name == "Hidden Geometry")
    assert preset.modeling_visibility == {"show_hidden_geometry": True}
    assert preset.face_mode == Style().face_mode          # the working look
    # The copy the menu activates keeps the switch, and so does a reload.
    copy = style_by_name("Hidden Geometry")
    assert copy.modeling_visibility == {"show_hidden_geometry": True}
    assert Style.from_dict(copy.to_dict()).modeling_visibility == {
        "show_hidden_geometry": True}


def test_other_presets_leave_hidden_geometry_alone():
    for preset in BUILTIN_STYLES:
        if preset.name != "Hidden Geometry":
            assert "show_hidden_geometry" not in preset.modeling_visibility


def test_picking_the_style_shows_hidden_geometry_and_syncs_the_menu():
    win = _window()
    try:
        scene = win.viewport.scene
        assert not scene.show_hidden_geometry
        win._apply_display_style(style_by_name("Hidden Geometry"))
        assert scene.show_hidden_geometry
        assert scene.display_style.name == "Hidden Geometry"
        assert win._style_actions["Hidden Geometry"].isChecked()
        assert win._act_hidden_geometry.isChecked()
    finally:
        _close(win)
