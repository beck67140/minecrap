from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
from math import floor
app = Ursina()
window.fps_counter.enabled = True
application.target_fps = 9999
textures = {
    1: load_texture("Grass.png"),
    2: load_texture("Dirt.png"),
    3: load_texture("Brick.png"),
    4: load_texture("Wood.png"),
    5: load_texture("Stone.png"),
    6: load_texture("Cobblestone2.png"),
    7: load_texture("Bedrock.png")
}
sky_bg = load_texture("Sky.png")
space_bg = load_texture("Space.png")
multiverse_bg = load_texture("Multiverse.png")
earth_bg = load_texture("Earthv2.png")
universe_bg = load_texture("Universe.png")
build_sound = Audio("Build_Sound.wav", loop=False, autoplay=False)
block_pick = 1
class Block(Button):
    def __init__(self, position=(0,0,0), texture=textures[1], breakable=True):
        super().__init__(
            parent=scene,
            position=position,
            model="Block.obj",
            origin=0.5,
            texture=texture,
            color=Color(1,1,random.uniform(0.9,1),1),
            highlight_color=color.light_gray,
            scale=0.5,
        )
        self.breakable = breakable
    def input(self, key):
        if self.hovered:
            if key == "left mouse down":
                build_sound.play()
                Block(position=self.position + mouse.normal, texture=textures[block_pick])
            elif key == "right mouse down" and self.breakable:
                build_sound.play()
                destroy(self)
class Sky(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model="sphere",
            texture=sky_bg,
            scale=150,
            double_sided=True
        )
class Space(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model="sphere",
            texture=space_bg,
            scale=750,
            double_sided=True
		)
class Multiverse(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model="sphere",
            texture=multiverse_bg,
            scale=15000,
            double_sided=True
        )
class Earth(Entity):
	def __init__(self):
		super().__init__(
			parent=scene,
			model="sphere",
			texture=earth_bg,
			scale=150.5,
			double_sided=False
		)
class Globe(Entity):
	def __init__(self):
		super().__init__(
			parent=scene,
			model="sphere",
			texture=earth_bg,
			scale=1,
			double_sided=True,
			x=10,
			y=6,
			z=10
		)
class Universe(Entity):
	def __init__(self):
		super().__init__(
			parent=scene,
			model="sphere",
			texture=universe_bg,
			scale=751,
			double_sided=True
		)
class Tree(Entity):
    def __init__(self, position=(0,0,0)):
        super().__init__(
            parent=scene,
            position=position,
            model="Lowpoly_tree_sample.obj",
            scale=(0.6,0.6,0.6),
            collider="mesh"
        )
def generate_trees(num_trees=2, terrain_size=20):
    for _ in range(num_trees):
        x = random.randint(0, terrain_size-1)
        y = 3
        z = random.randint(0, terrain_size-1)
        Tree(position=(x,y,z))
def generate_terrain():
    height = 5
    for z in range(20):
        for x in range(20):

            for y in range(height):
                if y == height-1:
                    Block(position=(x,y,z), texture=textures[1])
                elif y >= height - 3:
                    Block(position=(x,y,z), texture=textures[2])
                else:
                    Block(position=(x,y,z), texture=textures[5])
            Block(position=(x,-1,z), texture=textures[7], breakable=False)
def update():
    global block_pick
    for i in range(1,6):
        if held_keys[str(i)]:
            block_pick = i
            break
    if held_keys['shift']:
        if not player.is_crouching:
            player.is_crouching = True
            player.height = player.crouch_height
            player.camera_pivot.y = 1.5
            player.speed = player.crouch_speed
    else:
        if player.is_crouching:
            player.is_crouching = False
            player.height = player.stand_height
            player.camera_pivot.y = 2
            player.speed = player.stand_speed
    if mouse.middle:
        forward = Vec3(player.forward.x, 0, player.forward.z).normalized()
        place_pos = player.position + forward
        place_pos = Vec3(round(place_pos.x), floor(player.y), round(place_pos.z))
        hit = raycast(place_pos + Vec3(0, 1, 0), Vec3(0, -1, 0), distance=2, ignore=[player])
        if not hit.hit:
            Block(position=place_pos, texture=textures[block_pick])
            build_sound.play()
    if held_keys['r']:
        if not player.is_sprinting:
            player.is_sprinting = True
            player.speed = player.sprint_speed
    else:
        if player.is_sprinting:
            player.is_sprinting = False
            player.speed = player.stand_speed
    if held_keys["escape"]:
        application.quit()
    if player.y <= -42:
        player.position = (10,10,11.5)
player = FirstPersonController(position=(10,10,11.5))
player.cursor.visible = True
player.stand_height = 4
player.crouch_height = 3
player.is_crouching = False
player.crouch_speed = 1.5
player.stand_speed = player.speed
player.sprint_speed = player.speed + 5
player.is_sprinting = False
sky = Sky()
space = Space()
multiverse = Multiverse()
earth = Earth()
globe = Globe()
universe = Universe
generate_trees
generate_terrain()
if __name__ == "__main__":
    app.run()
