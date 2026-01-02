import numpy as np

def raycast(origin, direction, objects, max_distance=1000.0, epsilon=1e-6):
    direction = direction / np.linalg.norm(direction)
    closest_obj = None
    min_dist = max_distance

    for obj in objects:
        center = obj['center']
        radius = obj['radius']
        oc = center - origin
        t_ca = np.dot(oc, direction)
        if t_ca < 0:
            continue
        d2 = np.dot(oc, oc) - t_ca**2
        if d2 > radius**2 + epsilon:
            continue
        t_hc = np.sqrt(max(radius**2 - d2, 0.0))
        t0 = t_ca - t_hc
        t1 = t_ca + t_hc
        dist = t0 if t0 > epsilon else t1
        if epsilon < dist < min_dist:
            min_dist = dist
            closest_obj = obj

    if closest_obj:
        hit_point = origin + direction * min_dist
        return closest_obj, hit_point, min_dist
    return None, None, None


# Example usage
objects = [
    {'center': np.array([5, 0, 0]), 'radius': 1},
    {'center': np.array([10, 2, 0]), 'radius': 2}
]

origin = np.array([0, 0, 0])
direction = np.array([1, 0, 0])

hit_obj, hit_point, distance = raycast(origin, direction, objects)

if hit_obj:
    print(f"Hit object at {hit_point}, distance: {distance}")
else:
    print("No hit")
