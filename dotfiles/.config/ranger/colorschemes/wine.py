from ranger.gui.colorscheme import ColorScheme
from ranger.gui.color import *

class Wine(ColorScheme):
    progress_bar_color = red

    def use(self, context):
        fg, bg, attr = default_colors

        # 🎨 Палитра
        wine_red = 167
        wine_dark = 52
        wine_mid = 131

        soft_text = 252
        dim_text = 244
        black_text = 16

        exec_green = 120   # 👈 более спокойный зелёный (лучше с красным)

        if context.reset:
            fg = soft_text
            bg = -1

        if context.in_browser:

            # --- БАЗА ---
            fg = soft_text
            bg = -1

            if context.directory:
                fg = 174
                attr |= bold

            elif context.executable:
                fg = exec_green

            if context.empty or context.error:
                fg = dim_text

            if context.link:
                fg = 109

            # --- MARKED (space) ---
            if context.marked:
                fg = 231
                bg = wine_dark
                attr |= bold

            # --- SELECTED (курсор) ---
            if context.selected:
                fg = black_text   # 👈 ПРИНУДИТЕЛЬНО для ВСЕХ типов
                bg = wine_red
                attr |= bold

            # --- SELECTED + MARKED ---
            if context.selected and context.marked:
                fg = 231
                bg = 160
                attr |= bold

            if context.border:
                fg = wine_mid

            if context.cut or context.copied:
                attr |= bold

        if context.in_titlebar:
            if context.hostname:
                fg = wine_red
                attr |= bold
            elif context.directory:
                fg = 174
            else:
                fg = soft_text

        if context.in_statusbar:
            fg = soft_text
            bg = wine_dark

            if context.marked:
                fg = 231
                bg = wine_red

            if context.message:
                fg = black_text
                bg = wine_red

        if context.in_taskview:
            if context.title:
                fg = wine_red
                attr |= bold

            if context.selected:
                fg = black_text
                bg = wine_red

        return fg, bg, attr
