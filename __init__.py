def classFactory(iface):
    from .plugin import ScaleVisibilityManager
    return ScaleVisibilityManager(iface)
