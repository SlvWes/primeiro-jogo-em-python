import pygame

janela = pygame.display.set_mode([1024, 576])
nav_player = pygame.image.load("C:/Users/wesle/OneDrive/Documents/pygame/img/Corinthians.png").convert_alpha()
nav_lixo = pygame.image.load("C:/Users/wesle/OneDrive/Documents/pygame/img/lixo.png").convert_alpha()
pygame.display.set_caption("Matadolro da Porcada")

# Redimensiona para 64x64 pixels
nav_player = pygame.transform.scale(nav_player, (88, 100))
nav_lixo = pygame.transform.scale(nav_lixo, (80, 80))

imagem_fundo = pygame.image.load("C:/Users/wesle/OneDrive/Documents/pygame/img/Neo-quimica.jpg")

#posição nave do plyer
pos_y_player = 480
pos_x_player = 480
vel_nave_player = 0.5





loop = True

while loop:

    for events in pygame.event.get():

        if events.type == pygame.QUIT:
            loop = False


    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_w]:
        pos_y_player -= vel_nave_player
    elif teclas[pygame.K_s]:
        pos_y_player += vel_nave_player
    elif teclas[pygame.K_a]:
        pos_x_player -= vel_nave_player
    elif teclas[pygame.K_d]:
        pos_x_player += vel_nave_player





    janela.blit(imagem_fundo, (0, 0))
    janela.blit(nav_player, (pos_x_player, pos_y_player))
    janela.blit(nav_lixo, (480, 50) )

    pygame.display.update()




