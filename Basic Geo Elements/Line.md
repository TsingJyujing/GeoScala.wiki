# Line

## Introduction
This function should return two terminal points on this geodesic line segment.

## Operations

### Get distance to IGeoPoint
To get distance from a point to nearest point on line, you may use this function:
```scala
def geoTo(point: IGeoPoint): Double
```
### Convert Self to GeoJSON Object
See:<a href="https://tools.ietf.org/html/rfc7946#section-3.1.4">LineString</a> for more details about GeoJSON

## Appendix

### Implementing It
Important trait:`IGeoLine`

It's a data structure to describe a geodesic line on 2d-sphere, you may implement this function:

```scala
def getTerminalPoints: (IGeoPoint, IGeoPoint)
```

### Classes Extends `IGeoLine`
- `com.github.tsingjyujing.geo.element.mutable.GeoLine`
