import os
import sys
import pygame as pg
import random
import time

WIDTH, HEIGHT = 1100, 650
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_bound(obj_rct):
    yoko = True
    tate = True

    if obj_rct.left < 0 or WIDTH < obj_rct.right:
        yoko = False

    if obj_rct.top < 0 or HEIGHT < obj_rct.bottom:
        tate = False

    return yoko, tate

def gameover(screen: pg.Surface) -> None:
    black = pg.Surface((WIDTH, HEIGHT))
    black.fill((0, 0, 0))
    black.set_alpha(200)

    font = pg.font.Font(None, 80)
    txt = font.render("Game Over", True, (255, 255, 255))
    txt_rct = txt.get_rect()
    txt_rct.center = (WIDTH//2, HEIGHT//2)

    cry_img = pg.transform.rotozoom(
        pg.image.load("fig/8.png"),
        0,
        1.0
    )
    cry_rct = cry_img.get_rect()
    cry_rct.center = (WIDTH//2, HEIGHT//2 - 100)

    black.blit(cry_img, cry_rct)
    black.blit(txt, txt_rct)

    screen.blit(black, (0, 0))
    pg.display.update()

    time.sleep(5)

def init_bb_imgs():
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

def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    # bb_img = pg.Surface((20, 20))
    # pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)
    # bb_img.set_colorkey((0, 0, 0))
    bb_imgs, bb_accs = init_bb_imgs()
    bb_img = bb_imgs[0]

    bb_rct = bb_img.get_rect()
    bb_rct.center = random.randint(0, WIDTH), random.randint(0, HEIGHT)

    vx, vy = +5, +5

    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        screen.blit(bg_img, [0, 0]) 
        bb_img = bb_imgs[min(tmr//500, 9)]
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
        old_center = kk_rct.center
        
        for key, mv in DELTA.items():
            if key_lst[key]:
                kk_rct.move_ip(mv)

        if not all(check_bound(kk_rct)):
            kk_rct.center = old_center
        #kk_rct.move_ip(sum_mv)
        #bb_rct.move_ip(vx, vy)
        bb_rct.move_ip(avx, avy)
        yoko, tate = check_bound(bb_rct)

        if not yoko:
            vx *= -1

        if not tate:
            vy *= -1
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
