import os
import sys
import pygame as pg
import random
import time

WIDTH, HEIGHT = 1100, 650
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_bound(obj_rct):
    """
    画面内外判定関数

    引数：
        obj_rct : Rectオブジェクト

    戻り値：
        (横方向判定, 縦方向判定)
        画面内ならTrue、画面外ならFalse
    """
    yoko = True
    tate = True

    if obj_rct.left < 0 or WIDTH < obj_rct.right:
        yoko = False

    if obj_rct.top < 0 or HEIGHT < obj_rct.bottom:
        tate = False

    return yoko, tate

# def gameover(screen: pg.Surface) -> None:
#     """
#     Game Over画面を表示する関数

#     引数：
#         screen : 画面Surface

#     戻り値：
#         なし
#     """
#     black = pg.Surface((WIDTH, HEIGHT))
#     black.fill((0, 0, 0))
#     black.set_alpha(200)

#     font = pg.font.Font(None, 80)
#     txt = font.render("Game Over", True, (255, 255, 255))
#     txt_rct = txt.get_rect()
#     txt_rct.center = (WIDTH//2, HEIGHT//2)

#     cry_img = pg.transform.rotozoom(
#         pg.image.load("fig/8.png"),
#         0,
#         1.0
#     )
#     cry_rct = cry_img.get_rect()
#     cry_rct.center = (WIDTH//2, HEIGHT//2 - 100)

#     black.blit(cry_img, cry_rct)
#     black.blit(txt, txt_rct)

#     screen.blit(black, (0, 0))
#     pg.display.update()

#     time.sleep(5)
def gameover(screen: pg.Surface) -> None:
    """
     Game Over画面を表示する関数
    
    引数：
        screen : 画面Surface
    
    戻り値：
        なし
    """
    black = pg.Surface((WIDTH, HEIGHT))
    black.fill((0, 0, 0))
    black.set_alpha(150)

    # Game Over文字
    font = pg.font.Font(None, 80)
    txt = font.render("Game Over", True, (255, 255, 255))
    txt_rct = txt.get_rect()
    txt_rct.center = (WIDTH//2, HEIGHT//2)

    # 左のこうかとん
    cry_img_l = pg.transform.rotozoom(
        pg.image.load("fig/8.png"),
        0,
        0.9
    )
    cry_rct_l = cry_img_l.get_rect()
    cry_rct_l.center = (WIDTH//2 - 170, HEIGHT//2)

    # 右のこうかとん
    cry_img_r = pg.transform.flip(cry_img_l, True, False)
    cry_rct_r = cry_img_r.get_rect()
    cry_rct_r.center = (WIDTH//2 + 170, HEIGHT//2)

    # 黒背景
    screen.blit(black, (0, 0))

    # 左右こうかとん
    screen.blit(cry_img_l, cry_rct_l)
    screen.blit(cry_img_r, cry_rct_r)

    # Game Over
    screen.blit(txt, txt_rct)

    pg.display.update()
    time.sleep(5)

def init_bb_imgs():
    """
    爆弾画像リストと加速度リストを生成する関数

    戻り値：
        bb_imgs : 爆弾画像リスト
        bb_accs : 加速度リスト
    """
    bb_imgs = []
    bb_accs = []

    for r in range(1, 11):
        bb_img = pg.Surface((20*r, 20*r))
        pg.draw.circle(
            bb_img,
            (255, 0, 0),
            (10*r, 10*r),
            10*r
        )
        bb_img.set_colorkey((0, 0, 0))

        bb_imgs.append(bb_img)

    bb_accs = [a for a in range(1, 11)]

    return bb_imgs, bb_accs

# def get_kk_imgs():
#     return {
#         (0, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9),
#         (+5, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9),      # 右
#         (-5, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 180, 0.9),    # 左
#         (0, -5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 90, 0.9),     # 上
#         (0, +5): pg.transform.rotozoom(pg.image.load("fig/3.png"), -90, 0.9),    # 下
#     }
def get_kk_imgs():
    """
    移動方向に対応するこうかとん画像を生成する関数

    戻り値：
        移動方向をキー、
        こうかとん画像を値とする辞書
    """
    return {
        (0, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9),

        (+5, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9),
        (+5, -5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 45, 0.9),
        (0, -5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 90, 0.9),
        (-5, -5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 135, 0.9),
        (-5, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 180, 0.9),
        (-5, +5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 225, 0.9),
        (0, +5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 270, 0.9),
        (+5, +5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 315, 0.9),
    }

def calc_orientation(org: pg.Rect, dst: pg.Rect):
    """
    爆弾からこうかとんへの方向ベクトルを計算する関数

    引数：
        org : 爆弾Rect
        dst : こうかとんRect

    戻り値：
        (vx, vy)方向ベクトル
    """
    x_diff = dst.centerx - org.centerx
    y_diff = dst.centery - org.centery

    norm = (x_diff**2 + y_diff**2) ** 0.5

    if norm == 0:
        return 0, 0

    return 5 * x_diff / norm, 5 * y_diff / norm

def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_imgs = get_kk_imgs()
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    # bb_img = pg.Surface((20, 20))
    # pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)
    # bb_img.set_colorkey((0, 0, 0))
    bb_imgs, bb_accs = init_bb_imgs()
    bb_img = bb_imgs[0]

    bb_rct = bb_img.get_rect()
    bb_rct.center = random.randint(0, WIDTH), random.randint(0, HEIGHT)

    #vx, vy = +5, +5

    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        screen.blit(bg_img, [0, 0]) 
        bb_img = bb_imgs[min(tmr//500, 9)]
        vx, vy = calc_orientation(bb_rct, kk_rct)
        avx = vx * bb_accs[min(tmr//500, 9)]
        avy = vy * bb_accs[min(tmr//500, 9)]
        bb_rct.width = bb_img.get_rect().width
        bb_rct.height = bb_img.get_rect().height

        key_lst = pg.key.get_pressed()
        #sum_mv = [0, 0]
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        DELTA = {
            pg.K_UP: (0, -5),
            pg.K_DOWN: (0, +5),
            pg.K_LEFT: (-5, 0),
            pg.K_RIGHT: (+5, 0),
    }
        # old_center = kk_rct.center
        
        # for key, mv in DELTA.items():
        #     if key_lst[key]:
        #         kk_rct.move_ip(mv)
        old_center = kk_rct.center
        sum_mv = [0, 0]

        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]
                sum_mv[1] += mv[1]

        kk_rct.move_ip(sum_mv)

        if tuple(sum_mv) in kk_imgs:
            kk_img = kk_imgs[tuple(sum_mv)]
        if not all(check_bound(kk_rct)):
            kk_rct.center = old_center
        #kk_rct.move_ip(sum_mv)
        #bb_rct.move_ip(vx, vy)
        bb_rct.move_ip(avx, avy)
        # yoko, tate = check_bound(bb_rct)

        # if not yoko:
        #     vx *= -1

        # if not tate:
        #     vy *= -1
        if kk_rct.colliderect(bb_rct):
            gameover(screen)
            return

        screen.blit(bb_img, bb_rct)
        screen.blit(kk_img, kk_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
