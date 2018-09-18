# Polygon

If you want to create a polygon (may be with holes), you can use `com.github.tsingjyujing.geo.element.GeoPolygon` (without holes) or `com.github.tsingjyujing.geo.element.GeoPolygonWithHoles` (with holes)

## Create a Polygon

### Without Holes

#### create with points

For scala users:
```scala
val points: Iterable[IGeoPoint] = IndexedSeq(
    // List your points here
    IGeoPoint(121,30),
    IGeoPoint(121,31),
    //.....
)
val polygon = GeoPolygon(points)
```

Or if you'r using fucking Java:
```java
import com.github.tsingjyujing.geo.basic.IGeoPoint;
import com.github.tsingjyujing.geo.element.GeoPolygon;
import com.github.tsingjyujing.geo.element.mutable.GeoPoint$;
import scala.collection.JavaConverters;
import java.util.ArrayList;

final GeoPolygon polygon = GeoPolygon.apply(
        JavaConverters.asScalaIterableConverter(
                // Put your polygon info instead of this list
                new ArrayList<IGeoPoint>()
        ).asScala()
);
```

#### create from GeoJSON

```scala
val polygon = GeoJSONable.parseGeoPolygon(jsonString)
```


### With Holes

#### create with polygon(s)
```scala
val polygonInfo: GeoPolygon = GeoPolygon(polyPoints)
val holes: Iterable[GeoPolygon] = IndexedSeq(
    GeoPolygon(holePoints1),
    GeoPolygon(holePoints2),
    GeoPolygon(holePoints3)
    //.......
)
val polygon = GeoPolygonWithHoles(polygonInfo, holes)
```

#### create with points
You can also use `GeoPolygonWithHoles(polygon: Iterable[IGeoPoint], holes: Iterable[Iterable[IGeoPoint]])` to create it.

#### create with points (described like GeoJSON)
You can also use `GeoPolygonWithHoles(polygon: Iterable[Iterable[IGeoPoint]])` to create it.

The first element of polygon is the outside polygon and the `tail` of `polygon` are holes.

#### create from GeoJSON

```scala
val polygon = GeoJSONable.parseGeoPolygonWithHoles(jsonString)
```

## Usage

### contains
After created the polygon, you can use method `def contains(x: IGeoPoint): Boolean` to specify is a point in the polygon.

## toGeoJSONString

You can create a JSON string to describe this polygon, where the standard info is here: <a href="https://tools.ietf.org/html/rfc7946#section-3.1.6">Polygon</a>
