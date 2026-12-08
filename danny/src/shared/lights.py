"""Lighting rigs: soft pastel daylight (large area light = window key) and night (navy world + laptop glow + warm lamp)."""
import bpy, math
from . import core as C

def area(name, loc, target, size, energy, color='#ffffff', shape='RECTANGLE', size_y=None):
    d = bpy.data.lights.new(name, 'AREA')
    d.energy = energy; d.size = size; d.shape = shape
    if size_y: d.size_y = size_y
    d.color = C.hexc(color)[:3]
    o = bpy.data.objects.new(name, d); o.location = loc
    bpy.context.scene.collection.objects.link(o)
    t = C.empty(name + '_t', target)
    c = o.constraints.new('TRACK_TO'); c.target = t; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    return o

def point(name, loc, energy, color='#ffffff', radius=0.15):
    d = bpy.data.lights.new(name, 'POINT')
    d.energy = energy; d.shadow_soft_size = radius; d.color = C.hexc(color)[:3]
    o = bpy.data.objects.new(name, d); o.location = loc
    bpy.context.scene.collection.objects.link(o)
    return o

def day_rig(window_x=-3.6):
    C.world('#b9c6ee', 0.9)
    area('WindowKey', (window_x + 0.5, -0.5, 2.4), (0, 1.0, 0.7), 3.0, 450, '#fff4e3', size_y=3.2)
    area('RoomFill', (0.0, 0.5, 2.9), (0, 0.5, 0.0), 6.0, 140, '#fff8f0', size_y=6.0)
    area('SkyFill', (0.5, -5.0, 2.6), (0, 1.0, 0.8), 6.0, 90, '#dfe7ff', size_y=2.5)

def night_rig():
    C.world('#1d2340', 0.45)
    area('MoonFill', (0.0, -5.0, 3.5), (0, 1.0, 0.8), 6.0, 120, '#8ea2e8', size_y=4.0)
