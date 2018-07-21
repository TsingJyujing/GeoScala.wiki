# Point

## Introduction
The `IGeoPoint`(in `com.github.tsingjyujing.geo.basic`) -- which implemented as `com.github.tsingjyujing.geo.element.mutable.GeoPoint` and `com.github.tsingjyujing.geo.element.immutable.GeoPoint` -- specify an point on earch which can be described with Longitude and Latitude.

It accord with WGS84 (but there're no altitude because it not used frequencily in calculation and our earth is too..oo flat)

## Initialize

You can create an Point by position:

### Create from Longitude and Latitude
`GeoPoint(lng,lat)` (either `mutable` or `immutable`) or `IGeoPoint(lng,lat)` will create an mutable point.

### Create from IVector2
`GeoPoint(vec)` (either `mutable` or `immutable`)

Which X means Longitude and Y means Latitude.

## Operations

### Get Distance to Other Geo Objects
If we have two points `a` and `b` are all `IGeoPoint` (or it's implementation), `a.geoTo(b)` will return the distance of two point in **kilometer**.

You can also calculate the distance to other objects by implementing `GeoDistanceMeasurable[IGeoPoint]` and use `obj.geoTo(pnt)`.

There're some classes has implemented these interface like `GeoLine`

**New Feature:** You can use operator `~>` as alias of `geoTo` since 2.8.8. So the distance can be solved like this:

```scala
val d = a ~> b
```

### GeoHash Code
The `object IHashableGeoBlock` provides statical methods to convert data between Point and GeoHash, this GeoHash is quite different with the tradictional GeoHash because it provides an accuracy searching and indexing of geo points.

|Function|Free|Longitude Code|Latitude Code|
|-|-|-|-|
|Bits |2bit   |31bit   |31bit   |

- `createCodeTupleFromGps` Get longitude and latitude code from point
- `createCodeFromGps` Get geo hash code from point
- `createCodeFromCodeTuple` Get geo hash code from longitude and latitude code
- `revertGpsFromCodeTuple` Get point from longitude and latitude code
- `revertGpsFromCode` Get point from geo hash code
- `revertCodeTupleFromCode` Get  geo hash code from longitude and latitude code
Also can describe with this matrix:

|From\To|Point|Seperated Code|Geo Hash Code|
|-|-|-|-|
|Point   |-|`createCodeTupleFromGps`|`createCodeFromGps`|
|Seperated Code   |`revertGpsFromCodeTuple`|-|`createCodeFromCodeTuple`|
|Geo Hash Code   |`revertGpsFromCode`|`revertCodeTupleFromCode`|-|

### Convert self to GeoJSON Point
See:<a href="https://tools.ietf.org/html/rfc7946#section-3.1.2">Point</a> for more details about GeoJSON

### Convert to Vectors

#### Convert to Vector2
Use Mercator coordinates to describe point, getX AKA getLongitude and getY AKA getAltitude.

#### Convert to Vector3
As we known, GPS point can be described as a 3d point on a 2d sphere like manifold.
So we can convert 2-d described (longitude and latitude) into 3d position.

#### Do basic `+` and `-` operations to `IGeoPoint` or `IVector2`
- Two geo points do minus operation will get a `IVector2`
- A geo point minus or add a `IVector2` will get another `IGeoPoint`
- Can't add two `IGeoPoint`.

### Encrypte/Offset 地理坐标变换 (China only)
注意转换后坐标的逆转换在一些国家和地区是违法的，我愿意对自己的代码承担风险。但是该逆转方法也不能保证全局都能做到无误差，也不保证所有的逆向方法都有效。因为部分加密方法存在一定的信息损失，这些损失不一定能恢复。在生效区域全局都是单射单变量复函数的加密方法在本函数面前都是渣渣。如果坐标形式和经纬度差距太大可以采用线性回归变为近似线性以后再利用本方法。
最重要的一个trait是`com.github.tsingjyujing.geo.basic.operations.GeoTransformable`，你只需要继承这个trait，然后实现其中的`transform`方法（即加密过程）即可。解密（逆变）是使用加密自动实现的。
如果调用`inverseTransformFast`可以得到一个精度还算不错的结果，如果调用`inverseTransform`可以设置你想要的逆向精度。
在包`com.github.tsingjyujing.geo.util.convertor`中：
- BD09负责百度坐标的加解密
- GCJ02负责火星坐标的加解密
- WGS84就是不做任何变换
- ConvertorFactory是变换器的工厂方法类

## Appendix
### Implementing It
Important trait:`IGeoPoint`
All the geo point type has extends `com.github.tsingjyujing.geo.basic.IGeoPoint`, to extends this trait, you should implement these functions:
```scala
def getLongitude: Double
def getLatitude: Double
```
### Classes extends IGeoPoint in this library
- `com.github.tsingjyujing.geo.element.mutable.GeoPoint`
- `com.github.tsingjyujing.geo.element.immutable.GeoPoint`
- `com.github.tsingjyujing.geo.element.immutable.GeoPointValued`
- `com.github.tsingjyujing.geo.element.immutable.HashedGeoBlock`(because `com.github.tsingjyujing.geo.element.basic.IHashableGeoBlock` extends `IGeoPoint`)
